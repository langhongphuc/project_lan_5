from app.db.database import SessionLocal
from app.models.user_model import User
from app.models.research_projects_model import ResearchProject
from app.models.research_members_model import ResearchMember
from app.models.research_tasks_model import ResearchTask
from app.core.security import hash_password


def seed_data():
    db = SessionLocal()

    try:
        admin = db.query(User).filter(User.email == "admin@example.com").first()

        if admin is None:
            admin = User(
                full_name="Admin",
                email="admin@example.com",
                password_hash=hash_password("Admin123"),
                role="ADMIN",
                is_active=True
            )
            db.add(admin)

        owner = db.query(User).filter(User.email == "owner@example.com").first()

        if owner is None:
            owner = User(
                full_name="Nguyen Van Owner",
                email="owner@example.com",
                password_hash=hash_password("Owner123"),
                role="USER",
                is_active=True
            )
            db.add(owner)

        member1 = db.query(User).filter(User.email == "member1@example.com").first()

        if member1 is None:
            member1 = User(
                full_name="Nguyen Van Member 1",
                email="member1@example.com",
                password_hash=hash_password("Member123"),
                role="USER",
                is_active=True
            )
            db.add(member1)

        member2 = db.query(User).filter(User.email == "member2@example.com").first()

        if member2 is None:
            member2 = User(
                full_name="Nguyen Van Member 2",
                email="member2@example.com",
                password_hash=hash_password("Member123"),
                role="USER",
                is_active=True
            )
            db.add(member2)

        db.commit()

        db.refresh(admin)
        db.refresh(owner)
        db.refresh(member1)
        db.refresh(member2)

        project = db.query(ResearchProject).filter(ResearchProject.name == "Nghien cuu AI trong giao duc").first()

        if project is None:
            project = ResearchProject(
                name="Nghien cuu AI trong giao duc",
                description="Nghien cuu ung dung AI trong giao duc",
                owner_id=owner.id
            )

            db.add(project)
            db.commit()
            db.refresh(project)

        members = [
            (owner.id, "OWNER"),
            (member1.id, "MEMBER"),
            (member2.id, "MEMBER")
        ]

        for user_id, role in members:
            existing_member = db.query(ResearchMember).filter(
                ResearchMember.project_id == project.id,
                ResearchMember.user_id == user_id
            ).first()

            if existing_member is None:
                research_member = ResearchMember(
                    project_id=project.id,
                    user_id=user_id,
                    role=role
                )

                db.add(research_member)

        db.commit()

        task1 = db.query(ResearchTask).filter(ResearchTask.title == "Thu thap du lieu").first()

        if task1 is None:
            task1 = ResearchTask(
                project_id=project.id,
                title="Thu thap du lieu",
                description="Thu thap du lieu phuc vu nghien cuu",
                assignee_id=member1.id,
                status="TODO",
                priority="HIGH",
                due_date="2026-09-10"
            )

            db.add(task1)

        task2 = db.query(ResearchTask).filter(ResearchTask.title == "Phan tich du lieu").first()

        if task2 is None:
            task2 = ResearchTask(
                project_id=project.id,
                title="Phan tich du lieu",
                description="Phan tich va danh gia du lieu thu thap",
                assignee_id=member2.id,
                status="IN_PROGRESS",
                priority="MEDIUM",
                due_date="2026-09-20"
            )

            db.add(task2)

        task3 = db.query(ResearchTask).filter(ResearchTask.title == "Viet bao cao").first()

        if task3 is None:
            task3 = ResearchTask(
                project_id=project.id,
                title="Viet bao cao",
                description="Tong hop ket qua nghien cuu",
                assignee_id=owner.id,
                status="DONE",
                priority="LOW",
                due_date="2026-09-30"
            )

            db.add(task3)

        db.commit()

        print("Seed data thanh cong!")
        print()
        print("=== USERS ===")
        print("Admin   : admin@example.com / Admin123")
        print("Owner   : owner@example.com / Owner123")
        print("Member1 : member1@example.com / Member123")
        print("Member2 : member2@example.com / Member123")
        print()
        print("=== PROJECT ===")
        print(f"Project ID: {project.id}")
        print()
        print("=== TASKS ===")
        print("Thu thap du lieu")
        print("Phan tich du lieu")
        print("Viet bao cao")

    except Exception as e:
        db.rollback()
        print("Seed data that bai:", e)

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()