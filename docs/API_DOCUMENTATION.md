# API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication

Most endpoints require JWT authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your_access_token>
```

### Endpoints

### Authentication

#### Register User
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "SecurePass123",
  "full_name": "John Doe",
  "role": "agent"
}
```

#### Login
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=username&password=SecurePass123
```

Response:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

#### Get Current User
```http
GET /auth/me
Authorization: Bearer <token>
```

#### Refresh Token
```http
POST /auth/refresh
Authorization: Bearer <token>
```

### Users

#### List Users (Admin Only)
```http
GET /users?skip=0&limit=100
Authorization: Bearer <admin_token>
```

#### Get User by ID (Admin Only)
```http
GET /users/{user_id}
Authorization: Bearer <admin_token>
```

### Sensors

#### List Sensors
```http
GET /sensors?skip=0&limit=100
Authorization: Bearer <token>
```

#### Create Sensor
```http
POST /sensors
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Sensor Alpha",
  "sensor_type": "temperature",
  "device_id": "sensor_001",
  "latitude": 45.5,
  "longitude": -73.5,
  "location_name": "Montreal Forest"
}
```

#### Get Sensor Readings
```http
GET /sensors/{sensor_id}/readings
Authorization: Bearer <token>
```

### Predictions

#### Create Prediction
```http
POST /predictions/predict
Authorization: Bearer <token>
Content-Type: application/json

{
  "location_lat": 45.5,
  "location_lon": -73.5,
  "radius": 1000,
  "disaster_types": ["wildfire", "drought"]
}
```

Response:
```json
{
  "disaster_type": "wildfire",
  "probability": 0.75,
  "severity": "high",
  "confidence": 0.85,
  "model_name": "random_forest_wildfire",
  "model_version": "1.0.0",
  "recommendation": "Surveillance accrue nécessaire. Préparer équipements de lutte incendie."
}
```

#### List Predictions
```http
GET /predictions?skip=0&limit=100
Authorization: Bearer <token>
```

#### Get Model Metrics
```http
GET /predictions/models/metrics
Authorization: Bearer <token>
```

### Alerts

#### List Alerts
```http
GET /alerts?skip=0&limit=100
Authorization: Bearer <token>
```

#### Create Alert
```http
POST /alerts
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "High Temperature Alert",
  "description": "Temperature exceeded critical threshold",
  "alert_type": "wildfire",
  "level": "critical",
  "location_lat": 45.5,
  "location_lon": -73.5,
  "sensor_id": 1
}
```

#### Update Alert
```http
PATCH /alerts/{alert_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "acknowledged",
  "action_taken": "Deployed fire team"
}
```

### Chatbot

#### Chat with Assistant
```http
POST /chatbot/chat
Authorization: Bearer <token>
Content-Type: application/json

{
  "message": "What is the current wildfire risk?",
  "language": "fr"
}
```

Response:
```json
{
  "message": "Based on current sensor data, the wildfire risk is moderate...",
  "conversation_id": "conv_123",
  "sources": [],
  "confidence": 0.9
}
```

#### Get Chat History
```http
GET /chatbot/history/{conversation_id}
Authorization: Bearer <token>
```

### Administration

#### Get Dashboard Stats (Admin Only)
```http
GET /admin/dashboard
Authorization: Bearer <admin_token>
```

#### Get System Health (Admin Only)
```http
GET /admin/system/health
Authorization: Bearer <admin_token>
```

### WebSocket

#### Sensor Updates
```
WS /ws/sensor-updates
```

Real-time updates for sensor data and alerts.

## Error Responses

All endpoints may return error responses:

```json
{
  "detail": "Error message description"
}
```

Common HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 422: Validation Error
- 500: Internal Server Error

## Rate Limiting

API is rate-limited to 60 requests per minute per user.

## Pagination

List endpoints support pagination:
- `skip`: Number of items to skip (default: 0)
- `limit`: Number of items to return (default: 20, max: 100)
