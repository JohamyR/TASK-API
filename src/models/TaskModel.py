from src.database.db_postgres import db
from datetime import datetime

class Task(db.Model):
    __tablename__ = "tasks"

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status      = db.Column(db.String(50), default="pendiente")  # pendiente, en proceso, completado
    priority    = db.Column(db.String(50), default="media")      # baja, media, alta
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)
    user_id     = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    def __repr__(self):
        return f"<Task {self.title}>"