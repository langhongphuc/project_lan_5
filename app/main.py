from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import JSONResponse
from app.db.database import engine, Base
from app.models.user_model import User
from app.models.research_projects_model import ResearchProject
from app.models.research_members_model import ResearchMember
from app.models.research_tasks_model import ResearchTask
from app.routers.auth import router
from app.routers.research_projects import router as research_projects_router
from app.routers.users import router as users_router
from app.routers.research_tasks import router as research_tasks_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
app.include_router(research_projects_router)
app.include_router(users_router)
app.include_router(research_tasks_router)

@app.get("/health")
def health_check():
    return {
        'success': True,
        'status': 'ok',
        'message': 'System is running smoothly'
    }

@app.exception_handler(HTTPException)
def custom_http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            'success': False,
            'status_code': exc.status_code,
            'message': exc.detail,
            'error_type': 'HTTPException'
        }
    )

@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            'success': False,
            'status_code': status.HTTP_500_INTERNAL_SERVER_ERROR,
            'message': f'Internal Server Error: {str(exc)}',
            'error_type': type(exc).__name__
        }
    )