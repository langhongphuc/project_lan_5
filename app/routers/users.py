from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_admin, get_current_user
from app.models.user_model import User
from app.schemas.user import UserResponse
from sqlalchemy.orm import Session
from app.db.database import get_db

router = APIRouter(prefix='/users', tags=['Users'])

@router.get('/admin')
def admin_test(current_user: User = Depends(get_current_admin)):
    return {
        'message': 'Chào mừng Admin',
        'user_id': current_user.id,
        'email': current_user.email,
        'role': current_user.role
    }


@router.get('/me', response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.get('', response_model=list[UserResponse])
def get_users(
    name: str | None = None,
    email: str | None = None,
    is_active: bool | None = None,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    query = db.query(User)

    if name:
        query = query.filter(User.full_name.ilike(f'%{name}%'))

    if email:
        query = query.filter(User.email.ilike(f'%{email}%'))

    if is_active is not None:
        query = query.filter(User.is_active == is_active)

    return query.all()