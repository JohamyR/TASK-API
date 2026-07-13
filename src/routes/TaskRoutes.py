from flask import Blueprint

from flask import Blueprint, request, jsonify
from src.services.TaskService import TaskService
from src.utils.Security import Security

task_bp = Blueprint("tasks", __name__)

def get_user_from_token():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    return Security.verify_token(token)

@task_bp.route("/", methods=["GET"])
def get_tasks():
    user_id = get_user_from_token()
    if not user_id:
        return jsonify({"error": "Token inválido o expirado"}), 401
    response, status = TaskService.get_all_tasks(user_id)
    return jsonify(response), status

@task_bp.route("/", methods=["POST"])
def create_task():
    user_id = get_user_from_token()
    if not user_id:
        return jsonify({"error": "Token inválido o expirado"}), 401
    data        = request.get_json()
    title       = data.get("title")
    description = data.get("description", "")
    priority    = data.get("priority", "media")
    if not title:
        return jsonify({"error": "El título es obligatorio"}), 400
    response, status = TaskService.create_task(user_id, title, description, priority)
    return jsonify(response), status

@task_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id):
    user_id = get_user_from_token()
    if not user_id:
        return jsonify({"error": "Token inválido o expirado"}), 401
    response, status = TaskService.get_task(task_id, user_id)
    return jsonify(response), status

@task_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    user_id = get_user_from_token()
    if not user_id:
        return jsonify({"error": "Token inválido o expirado"}), 401
    data = request.get_json()
    response, status = TaskService.update_task(task_id, user_id, data)
    return jsonify(response), status

@task_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    user_id = get_user_from_token()
    if not user_id:
        return jsonify({"error": "Token inválido o expirado"}), 401
    response, status = TaskService.delete_task(task_id, user_id)
    return jsonify(response), status