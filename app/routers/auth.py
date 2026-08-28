from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user_model import User
from app.schemas.user import UserRegister, UserResponse
from app.core.security import create_access_token, hash_password, verify_password
from app.schemas.user import TokenResponse, UserLogin

router = APIRouter(prefix='/auth', tags=['Authentication'])

@router.post('/register', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Email đã tồn tại'
        )

    password_hash = hash_password(user_data.password)

    new_user = User(
        email = user_data.email,
        password_hash = password_hash,
        full_name = user_data.full_name,
        role = 'USER',
        is_active = True
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post('/login', response_model=TokenResponse)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail='Sai thông tin đăng nhập'
        )

    if not verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail='Sai thông tin đăng nhập'
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Tài khoản không hoạt động'
        )

    if user_data.device_name:
        print(f'User {user_data.email} đăng nhập từ {user_data.device_name}')

    access_token = create_access_token(
        user_id=user.id,
        role=user.role
    )

    return {
        'access_token': access_token,
        'token_type': 'bearer',
        'user_info': {
            'id': user.id,
            'email': user.email,
            'role': user.role
        }
    }