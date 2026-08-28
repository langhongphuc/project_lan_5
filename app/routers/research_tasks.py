from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user_model import User
from app.services.research_task_service import get_research_task, update_research_task, delete_research_task, assign_research_task
from app.schemas.research_task import ResearchTaskUpdate, AssignTaskRequest, ResearchTaskResponse

router = APIRouter(prefix='/research-tasks', tags=['Research Tasks'])

@router.get(
    '/{task_id}', 
    response_model=ResearchTaskResponse,
    status_code=status.HTTP_200_OK,
    summary='Xem chi tiết nhiệm vụ nghiên cứu',
    description='Chỉ thành viên của đề tài mới được xem nhiệm vụ nghiên cứu'
)
def get_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_research_task(task_id, current_user, db)


@router.patch(
    '/{task_id}',
    response_model=ResearchTaskResponse,
    status_code=status.HTTP_200_OK,
    summary='Cập nhật nhiệm vụ nghiên cứu',
    description='Chỉ OWNER hoặc ASSIGNEE được phép cập nhật nhiệm vụ nghiên cứu.'
)
def update_task(
    task_id: int,
    task_data: ResearchTaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return update_research_task(task_id, task_data, current_user, db)


@router.delete(
    '/{task_id}', 
    status_code=status.HTTP_204_NO_CONTENT,
    summary='Xóa nhiệm vụ nghiên cứu',
    description='Chỉ OWNER của đề tài nghiên cứu được phép xóa nhiệm vụ'
)
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    delete_research_task(task_id, current_user, db)

    return None


@router.patch(
    '/{task_id}/assignee',
    response_model=ResearchTaskResponse,
    status_code=status.HTTP_200_OK,
    summary='Gán thành viên cho nhiệm vụ',
    description='Chỉ OWNER được gán nhiệm vụ. Người được gán phải là thành viên của đề tài'
)
def assign_task(
    task_id: int,
    assignee_data: AssignTaskRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return assign_research_task(task_id, assignee_data.assignee_id, current_user, db)