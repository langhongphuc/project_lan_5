from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.research_projects_model import ResearchProject
from app.models.research_members_model import ResearchMember
from app.models.user_model import User

def add_member(project_id: int, user_id: int, db: Session):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy người dùng"
        )

    existing_member = db.query(ResearchMember).filter(ResearchMember.project_id == project_id, ResearchMember.user_id == user_id).first()

    if existing_member is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Người dùng đã là thành viên của đề tài"
        )

    new_member = ResearchMember(
        project_id=project_id,
        user_id=user_id,
        role="MEMBER"
    )

    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member


def remove_member(project: ResearchProject, user_id: int, db: Session):
    if user_id == project.owner_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không được xóa OWNER cuối cùng"
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == project.id, ResearchMember.user_id == user_id).first()
    
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Người dùng không phải thành viên của đề tài"
        )

    db.delete(member)
    db.commit()


def get_members(project_id: int, db: Session):
    members = db.query(ResearchMember, User).join(User, User.id == ResearchMember.user_id).filter(ResearchMember.project_id == project_id).all()

    return members