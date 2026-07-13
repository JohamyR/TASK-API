from src.database.db_postgres import db

class User(db.Model):
    __tablename__ = "users"

    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(100), nullable=False)
    email    = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    tasks    = db.relationship("Task", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.email}>"