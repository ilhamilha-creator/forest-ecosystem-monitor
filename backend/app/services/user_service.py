"""
User Service
Business logic for user management (admin)
"""

from typing import Optional, Tuple

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User, UserRole
from app.repositories import user_repository as repo
from app.schemas.user import UserUpdate


async def list_users(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 20,
    role: Optional[str] = None,
    search: Optional[str] = None,
) -> Tuple[list[User], int]:
    role_enum = UserRole(role) if role else None
    return await repo.list_users(db, skip, limit, role_enum, search)


async def get_user_or_404(db: AsyncSession, user_id: int) -> User:
    user = await repo.get_user(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user


async def update_user(db: AsyncSession, user_id: int, data: UserUpdate) -> User:
    """Admin update of user profile/role/status"""
    user = await get_user_or_404(db, user_id)
    updates = data.model_dump(exclude_unset=True)

    # Prevent admin from demoting/deactivating themselves
    if data.is_active is False or (data.role and data.role != user.role):
        # caller must ensure target != current admin; enforced in endpoint
        pass

    return await repo.update_user(db, user, **updates)
