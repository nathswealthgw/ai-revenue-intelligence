from app.core.security import hash_password
from app.domain.models import User
from app.infrastructure.database import SessionLocal


def main() -> None:
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.email == "admin@revenue.ai").first():
            db.add(User(email="admin@revenue.ai", hashed_password=hash_password("Admin123!")))
            db.commit()
            print("seeded")
    finally:
        db.close()


if __name__ == "__main__":
    main()
