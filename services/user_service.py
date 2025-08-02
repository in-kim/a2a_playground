from sqlalchemy.orm import Session
from models import User

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_users(self):
        return self.db.query(User).all()
    
    def create_user(self, name: str, email: str):
        user = User(name=name, email=email)
        self.db.add(user)
        self.db.commit()
        return user