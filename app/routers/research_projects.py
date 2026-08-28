from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user_model import User
from app.schemas.research_project import ResearchProjectCreate, ResearchProjectResponse, ResearchProjectUpdate, AddMemberRequest, ResearchMemberResponse
from app.services.research_project_service import create_project, get_projects, get_project, check_owner, check_member, update_project, delete_project
from app.services.research_member_service import add_member as add_member_service, remove_member as remove_member_service, get_members
from app.schemas.research_task import ResearchTaskCreate
from app.services.research_task_service import create_research_task, get_project_research_tasks
from app.schemas.research_task import ResearchTaskResponse

router = APIRouter(prefix="/research-projects", tags=["Research Projects"])

@router.post(
    "",
    response_model=ResearchProjectResponse, 
    status_code=status.HTTP_201_CREATED,
    summary='Tạo đề tài nghiên cứu',
    description='User đã đăng nhập tạo đề tài và tự động trở thành OWNER.'
)
def create_research_project(
    project_data: ResearchProjectCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return create_project(project_data, current_user, db)


@router.get("", response_model=list[ResearchProjectResponse])
def get_research_projects(
    name: str | None = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_projects(name, current_user, db)


@router.get("/{project_id}", response_model=ResearchProjectResponse)
def get_research_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_member(project_id, current_user, db)

    return project


@router.put("/{project_id}", response_model=ResearchProjectResponse)
def update_research_project(
    project_id: int,
    project_data: ResearchProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_owner(project, current_user)

    return update_project(project, project_data, db)


@router.patch("/{project_id}", response_model=ResearchProjectResponse)
def patch_research_project(
    project_id: int,
    project_data: ResearchProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_owner(project, current_user)

    return update_project(project, project_data, db)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_research_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_owner(project, current_user)
    delete_project(project, db)

    return None


@router.post("/{project_id}/members", status_code=status.HTTP_201_CREATED)
def add_member(
    project_id: int,
    member_data: AddMemberRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_owner(project, current_user)
    new_member = add_member_service(project_id, member_data.user_id, db)

    return {
        "message": "Thêm thành viên thành công",
        "project_id": project_id,
        "user_id": new_member.user_id
    }


@router.delete("/{project_id}/members/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_member(
    project_id: int,
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_owner(project, current_user)
    remove_member_service(project, user_id, db)

    return None


@router.get("/{project_id}/members", response_model=list[ResearchMemberResponse])
def get_project_members(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = get_project(project_id, db)
    check_member(project_id, current_user, db)
    members = get_members(project_id, db)

    result = []

    for member, user in members:
        result.append(
            ResearchMemberResponse(
                user_id=user.id,
                full_name=user.full_name,
                email=user.email,
                role=member.role
            )
        )

    return result


@router.post('/{project_id}/research-tasks', status_code=status.HTTP_201_CREATED)
def create_task(
    project_id: int,
    task_data: ResearchTaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return create_research_task(project_id, task_data, current_user, db)


@router.get('/{project_id}/research-tasks', response_model=list[ResearchTaskResponse])
def get_research_tasks(
    project_id: int,
    status: str | None = Query(default=None),
    priority: str | None = Query(default=None),
    assignee: int | None = Query(default=None),
    title: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort_by: str = Query(default='created_at'),
    sort_order: str = Query(default='desc'),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_project_research_tasks(
        project_id=project_id,
        task_status=status,
        priority=priority,
        assignee=assignee,
        title=title,
        page=page,
        size=size,
        sort_by=sort_by,
        sort_order=sort_order,
        current_user=current_user,
        db=db
    )