from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.research_projects_model import ResearchProject
from app.models.research_members_model import ResearchMember
from app.models.user_model import User
from app.schemas.research_project import ResearchProjectCreate, ResearchProjectUpdate

def create_project(
    project_data: ResearchProjectCreate,
    current_user: User,
    db: Session
):
    new_project = ResearchProject(
        name=project_data.name,
        description=project_data.description,
        owner_id=current_user.id
    )

    db.add(new_project)
    db.flush()

    owner_member = ResearchMember(
        project_id = new_project.id,
        user_id = current_user.id,
        role = 'OWNER'
    )

    db.add(owner_member)
    db.commit()
    db.refresh(new_project)

    return new_project


def get_projects(
    name: str | None,
    current_user: User,
    db: Session
):
    owner_projects = db.query(ResearchProject).filter(ResearchProject.owner_id == current_user.id).all()
    member_projects = db.query(ResearchProject).join(ResearchMember, ResearchMember.project_id == ResearchProject.id).filter(ResearchMember.user_id == current_user.id).all()
    projects = owner_projects + member_projects
 
    if name is not None:
        projects = [project for project in projects if name.lower() in project.name.lower()]

    return projects


def get_project(project_id: int, db: Session):
    project = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy đề tài nghiên cứu"
        )

    return project


def check_owner(project: ResearchProject, current_user: User):
    if project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ OWNER mới được thực hiện thao tác này"
        )


def check_member(project_id: int, current_user: User, db: Session):
    member = (db.query(ResearchMember).filter(ResearchMember.project_id == project_id, ResearchMember.user_id == current_user.id).first())

    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bạn không phải thành viên của đề tài này"
        )


def update_project(project: ResearchProject, project_data: ResearchProjectUpdate, db: Session):
    if project_data.name is not None:
        project.name = project_data.name

    if project_data.description is not None:
        project.description = project_data.description

    db.commit()
    db.refresh(project)

    return project


def delete_project(project: ResearchProject, db: Session):
    db.delete(project)
    db.commit()