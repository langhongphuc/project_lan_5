from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.research_projects_model import ResearchProject
from app.models.research_members_model import ResearchMember
from app.models.research_tasks_model import ResearchTask
from app.models.user_model import User
from app.schemas.research_task import ResearchTaskCreate, ResearchTaskUpdate

def create_research_task(
    project_id: int,
    task_data: ResearchTaskCreate,
    current_user: User,
    db: Session
):
    project = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy đề tài nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không phải là thành viên của đề tài này'
        )

    new_task = ResearchTask(
        project_id = project_id,
        title = task_data.title,
        description = task_data.description,
        due_date = task_data.due_date,
        priority = task_data.priority
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def get_research_tasks(project_id: int, current_user: User, db: Session):
    project = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy đề tài nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không phải thành viên của đề tài này'
        )

    tasks = db.query(ResearchTask).filter(ResearchTask.project_id == project_id).all()

    return tasks


def get_research_task(task_id: int, current_user: User, db: Session):
    task = db.query(ResearchTask).filter(ResearchTask.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy nhiệm vụ nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == task.project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không thuộc đề tài nghiên cứu này'
        )

    return task


def update_research_task(
    task_id: int,
    task_data: ResearchTaskUpdate,
    current_user: User,
    db: Session
):
    task = db.query(ResearchTask).filter(ResearchTask.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy nhiệm vụ nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == task.project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không thuộc đề tài nghiên cứu này'
        )

    if member.role != 'OWNER' and task.assignee_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không có quyền sửa nhiệm vụ này'
        )

    update_data = task_data.model_dump(exclude_unset=True)

    if 'title' in update_data:
        task.title = update_data['title']

    if 'description' in update_data:
        task.description = update_data['description']

    if 'due_date' in update_data:
        task.due_date = update_data['due_date']

    if 'priority' in update_data:
        task.priority = update_data['priority']

    if 'status' in update_data:
        task.status = update_data['status']

    db.commit()
    db.refresh(task)

    return task


def delete_research_task(task_id: int, current_user: User, db: Session):
    task = db.query(ResearchTask).filter(ResearchTask.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy nhiệm vụ nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == task.project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không thuộc đề tài nghiên cứu này'
        )

    if member.role != 'OWNER':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Chỉ OWNER mới được xóa nhiệm vụ'
        )

    db.delete(task)
    db.commit()

    return None


def assign_research_task(
    task_id: int,
    assignee_id: int,
    current_user: User,
    db: Session
):
    task = db.query(ResearchTask).filter(ResearchTask.id == task_id).first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy nhiệm vụ nghiên cứu'
        )

    current_member = db.query(ResearchMember).filter(ResearchMember.project_id == task.project_id, ResearchMember.user_id == current_user.id).first()
    if current_member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không thuộc đề tài nghiên cứu này'
        )

    if current_member.role != 'OWNER':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Chỉ OWNER mới được gán nhiệm vụ'
        )

    assignee = db.query(ResearchMember).filter(ResearchMember.project_id == task.project_id, ResearchMember.user_id == assignee_id).first()
    if assignee is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Người được gán phải là thành viên của đề tài'
        )

    task.assignee_id = assignee_id

    db.commit()
    db.refresh(task)

    return task


def get_project_research_tasks(
    project_id: int,
    task_status: str | None,
    priority: str | None,
    assignee: int | None,
    title: str | None,
    page: int,
    size: int,
    sort_by: str,
    sort_order: str,
    current_user: User,
    db: Session
):
    project = db.query(ResearchProject).filter(ResearchProject.id == project_id).first()
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Không tìm thấy đề tài nghiên cứu'
        )

    member = db.query(ResearchMember).filter(ResearchMember.project_id == project_id, ResearchMember.user_id == current_user.id).first()
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Bạn không thuộc đề tài nghiên cứu này'
        )

    query = db.query(ResearchTask).filter(ResearchTask.project_id == project_id)

    if task_status is not None:
        task_status = task_status.upper()

        if task_status not in ['TODO', 'IN_PROGRESS', 'DONE']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Status phải là TODO, IN_PROGRESS hoặc DONE'
            )

        query = query.filter(ResearchTask.status == task_status)

    if priority is not None:
        priority = priority.upper()

        if priority not in ['LOW', 'MEDIUM', 'HIGH']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Priority phải là LOW, MEDIUM hoặc HIGH'
            )
        
        query = query.filter(ResearchTask.priority == priority)

    if assignee is not None:
        query = query.filter(ResearchTask.assignee_id == assignee)

    if title is not None:
        title = title.strip()

        if title != '':
            query = query.filter(ResearchTask.title.contains(title))

    if sort_by == 'created_at':
        sort_column = ResearchTask.created_at
    elif sort_by == 'due_date':
        sort_column = ResearchTask.due_date
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='sort_by chỉ được là created_at hoặc due_date'
        )

    if sort_order == 'asc':
        query = query.order_by(sort_column.asc())
    elif sort_order == 'desc':
        query = query.order_by(sort_column.desc())
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='sort_order chỉ được là asc hoặc desc'
        )

    offset = (page - 1) * size
    query = query.offset(offset).limit(size)

    return query.all()