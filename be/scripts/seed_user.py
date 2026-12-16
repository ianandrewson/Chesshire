import sys

from sqlalchemy import select

from app.database import SessionLocal
from app.models.users import User
from app.config import settings

def main() -> int:
  if not settings.seed_user_email:
    print("No SEED_USER_EMAIL is not set", file=sys.stderr)
    return 1
  with SessionLocal() as db:
    # check for user
    user = db.scalars(select(User).where(User.email == settings.seed_user_email)).first()
    if user is None:
      db.add(User(email=settings.seed_user_email))
      db.commit()
      print("Created User.")
    else:
      print("User already exists.")
  return 0

if __name__ == "__main__":
  sys.exit(main())