"""
User Repository
Data access layer for users
"""

from typing import Optional, Tuple

from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User, UserRole


async def list_users(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    role: Optional[UserRole] = None,
    search: Optional[str] = None,
) -> Tuple[list[User], int]:
    """List users with pagination and filters (admin only)"""
    query = select(User)
    count_query = select(func.count(User.id))

    if role:
        query = query.where(User.role == role)
        count_query = count_query.where(User.role == role)
    if search:
        pattern = f"%{search}%"
        query = query.where(
            or_(User.email.ilike(pattern), User.username.ilike(pattern))
        )
        count_query = count_query.where(
            or_(User.email.ilike(pattern), User.username.ilike(pattern))
        )

    total = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(
        query.order_by(User.id).offset(skip).limit(limit)
    )
    return list(result.scalars().all()), total


async def get_user(db: AsyncSession, user_id: int) -> Optional[User]:
    """Get a user by ID"""
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


async def update_user(db: AsyncSession, user: User, **kwargs) -> User:
    """Update user fields"""
    for key, value in kwargs.items():
        if value is not None and hasattr(user, key):
            setattr(user, key, value)
    await db.flush()
    await db.refresh(user)
    return user
