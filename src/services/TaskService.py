from src.models.TaskModel import Task
from src.database.db_postgres import db

class TaskService:

    @staticmethod
    def get_all_tasks(user_id):
        tasks = Task.query.filter_by(user_id=user_id).all()
        return [{"id": t.id, "title": t.title, "description": t.description,
                 "status": t.status, "priority": t.priority,
                 "created_at": t.created_at.strftime("%Y-%m-%d %H:%M")} for t in tasks], 200

    @staticmethod
    def get_task(task_id, user_id):
        task = Task.query.filter_by(id=task_id, user_id=user_id).first()
        if not task:
            return {"error": "Tarea no encontrada"}, 404
        return {"id": task.id, "title": task.title, "description": task.description,
                "status": task.status, "priority": task.priority,
                "created_at": task.created_at.strftime("%Y-%m-%d %H:%M")}, 200

    @staticmethod
    def create_task(user_id, title, description, priority):
        new_task = Task(title=title, description=description,
                        priority=priority, user_id=user_id)
        db.session.add(new_task)
        db.session.commit()
        return {"message": "Tarea creada exitosamente", "id": new_task.id}, 201

    @staticmethod
    def update_task(task_id, user_id, data):
        task = Task.query.filter_by(id=task_id, user_id=user_id).first()
        if not task:
            return {"error": "Tarea no encontrada"}, 404
        task.title       = data.get("title", task.title)
        task.description = data.get("description", task.description)
        task.status      = data.get("status", task.status)
        task.priority    = data.get("priority", task.priority)
        db.session.commit()
        return {"message": "Tarea actualizada exitosamente"}, 200

    @staticmethod
    def delete_task(task_id, user_id):
        task = Task.query.filter_by(id=task_id, user_id=user_id).first()
        if not task:
            return {"error": "Tarea no encontrada"}, 404
        db.session.delete(task)
        db.session.commit()
        return {"message": "Tarea eliminada exitosamente"}, 200