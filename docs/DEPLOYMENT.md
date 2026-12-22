# Deployment Guide

## Prerequisites

- Docker & Docker Compose installed
- Cloud provider account (AWS/GCP/Azure) - optional
- Domain name (optional for production)
- SSL certificates (for production HTTPS)

## Local Development

### 1. Clone the Repository

```bash
git clone <repository-url>
cd forest-ecosystem-monitor
```

### 2. Configure Environment Variables

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 3. Start Services with Docker Compose

```bash
docker-compose up -d
```

This will start:
- PostgreSQL with PostGIS (port 5432)
- Redis (port 6379)
- Mosquitto MQTT Broker (port 1883)
- Backend API (port 8000)
- Frontend (port 3000)

### 4. Run Database Migrations

```bash
docker-compose exec backend alembic upgrade head
```

### 5. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- MQTT Broker: mqtt://localhost:1883

## Production Deployment

### Docker Compose Production

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  postgres:
    image: postgis/postgis:15-3.3
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ${DB_NAME}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: always

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    restart: always

  mosquitto:
    image: eclipse-mosquitto:2.0
    ports:
      - "1883:1883"
      - "9001:9001"
    volumes:
      - ./mosquitto/config:/mosquitto/config
    restart: always

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: postgresql+asyncpg://${DB_USER}:${DB_PASSWORD}@postgres:5432/${DB_NAME}
      REDIS_URL: redis://redis:6379/0
      SECRET_KEY: ${SECRET_KEY}
      DEBUG: "false"
    depends_on:
      - postgres
      - redis
      - mosquitto
    restart: always

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    environment:
      NEXT_PUBLIC_API_URL: ${API_URL}
    depends_on:
      - backend
    restart: always

volumes:
  postgres_data:
  redis_data:
```

Deploy:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

### AWS Deployment

#### Option 1: AWS ECS (Elastic Container Service)

1. **Push Images to ECR**

```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Tag and push backend
docker tag forest_backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/forest-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/forest-backend:latest

# Tag and push frontend
docker tag forest_frontend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/forest-frontend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/forest-frontend:latest
```

2. **Create ECS Task Definition**

Use AWS Console or CLI to create task definitions for backend and frontend.

3. **Create ECS Service**

```bash
aws ecs create-service \
  --cluster forest-cluster \
  --service-name forest-backend \
  --task-definition forest-backend \
  --desired-count 2 \
  --launch-type FARGATE
```

4. **Configure Load Balancer**

Use Application Load Balancer to distribute traffic.

#### Option 2: AWS EC2 with Docker

1. **Launch EC2 Instance**

- Instance type: t3.medium or larger
- AMI: Ubuntu 22.04 LTS
- Security groups: Allow ports 80, 443, 22

2. **Install Docker**

```bash
ssh ubuntu@<instance-ip>
sudo apt update
sudo apt install docker.io docker-compose -y
sudo usermod -aG docker ubuntu
```

3. **Deploy Application**

```bash
git clone <repository-url>
cd forest-ecosystem-monitor
cp .env.example .env
# Edit .env
docker-compose -f docker-compose.prod.yml up -d
```

4. **Configure Nginx Reverse Proxy**

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

5. **Enable SSL with Let's Encrypt**

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### Google Cloud Deployment

#### Google Cloud Run

1. **Build and Push Images**

```bash
# Backend
gcloud builds submit --tag gcr.io/PROJECT_ID/forest-backend ./backend
gcloud run deploy forest-backend --image gcr.io/PROJECT_ID/forest-backend --platform managed

# Frontend
gcloud builds submit --tag gcr.io/PROJECT_ID/forest-frontend ./frontend
gcloud run deploy forest-frontend --image gcr.io/PROJECT_ID/forest-frontend --platform managed
```

2. **Configure Cloud SQL**

```bash
gcloud sql instances create forest-db \
  --database-version POSTGRES_15 \
  --tier db-f1-micro \
  --region us-central1
```

3. **Set Environment Variables**

```bash
gcloud run services update forest-backend \
  --set-env-vars DATABASE_URL=postgresql+asyncpg://USER:PASS@/DB?host=/cloudsql/PROJECT:REGION:INSTANCE
```

### Azure Deployment

#### Azure Container Instances

```bash
# Create resource group
az group create --name forest-rg --location eastus

# Create container registry
az acr create --resource-group forest-rg --name forestacr --sku Basic

# Build and push images
az acr build --registry forestacr --image forest-backend:latest ./backend
az acr build --registry forestacr --image forest-frontend:latest ./frontend

# Deploy containers
az container create \
  --resource-group forest-rg \
  --name forest-backend \
  --image forestacr.azurecr.io/forest-backend:latest \
  --cpu 1 --memory 2
```

## Monitoring & Logging

### Prometheus + Grafana

```yaml
# Add to docker-compose.yml
prometheus:
  image: prom/prometheus
  ports:
    - "9090:9090"
  volumes:
    - ./prometheus.yml:/etc/prometheus/prometheus.yml

grafana:
  image: grafana/grafana
  ports:
    - "3001:3000"
  environment:
    GF_SECURITY_ADMIN_PASSWORD: admin
```

### Log Aggregation

Use ELK Stack or CloudWatch for centralized logging.

## Backup Strategy

### Database Backups

```bash
# Automated daily backup
docker-compose exec postgres pg_dump -U postgres forest_monitor > backup_$(date +%Y%m%d).sql
```

### AWS RDS Backup

Enable automated backups in RDS console (retention: 7-30 days).

## Security Checklist

- [ ] Change default passwords
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall rules
- [ ] Enable rate limiting
- [ ] Set up monitoring alerts
- [ ] Regular security updates
- [ ] Backup strategy in place
- [ ] Audit logging enabled
- [ ] Secrets managed securely (AWS Secrets Manager / HashiCorp Vault)

## Scaling

### Horizontal Scaling

- Use Kubernetes for auto-scaling
- Configure load balancer
- Use managed databases (RDS, Cloud SQL)

### Vertical Scaling

- Increase instance size based on load
- Monitor CPU/memory usage
- Adjust database connection pool

## Troubleshooting

### Container Won't Start

```bash
docker-compose logs backend
docker-compose logs frontend
```

### Database Connection Issues

```bash
docker-compose exec postgres psql -U postgres -d forest_monitor
```

### MQTT Connection Issues

```bash
docker-compose exec mosquitto mosquitto_sub -h localhost -t "forest/sensors/#"
```

## Support

For deployment issues, contact: devops@forest-monitor.com
