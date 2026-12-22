"""
Pytest Configuration and Fixtures
"""

import pytest
import asyncio
from typing import Generator, AsyncGenerator
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool
from httpx import AsyncClient

from app.main import app
from app.core.database import Base, get_db

# In-memory SQLite: works everywhere (no external Postgres needed)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# StaticPool keeps a single shared in-memory DB across connections
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
    echo=False,
)
TestSessionLocal = async_sessionmaker(test_engine, expire_on_commit=False)


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """Create event loop for async tests"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """Create a test database session"""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with TestSessionLocal() as session:
        yield session

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="function")
async def client(db_session: AsyncSession) -> Generator:
    """Create test client with database override"""
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
async def async_client(db_session: AsyncSession) -> AsyncGenerator:
    """Create async test client"""
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest.fixture
def auth_headers(client: TestClient) -> dict:
    """Create authenticated user and return headers"""
    # Register user
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "SecurePass123"
        }
    )

    # Login
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "testuser",
            "password": "SecurePass123"
        }
    )
    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
async def admin_auth_headers(client: TestClient, db_session: AsyncSession) -> dict:
    """Create admin user and return headers"""
    # Register (public registration always creates AGENT - no role escalation)
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "admin@example.com",
            "username": "admin",
            "password": "AdminPass123"
        }
    )

    # Promote to admin directly in DB (simulates admin-created account)
    from sqlalchemy import update
    from app.models.user import User, UserRole

    await db_session.execute(
        update(User).where(User.username == "admin").values(role=UserRole.ADMIN)
    )
    await db_session.commit()

    # Login
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "admin",
            "password": "AdminPass123"
        }
    )
    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}
