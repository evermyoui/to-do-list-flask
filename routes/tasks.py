from flask import Blueprint, request
from models.task import Task
from extensions import db
from schemas.task import TaskSchema

task_bp = Blueprint("task", __name__)


# GET
@task_bp.route("/person/<int:person_id>/task/")
def all_person_todos(person_id):
    tasks = Task.query.filter_by(person_id=person_id).all()
    return TaskSchema(many=True).dump(tasks)

@task_bp.route("/person/<int:person_id>/task/<int:task_id>")
def get_task(person_id, task_id):
    task = Task.query.get_or_404(task_id)
    if task.person_id == person_id :
        return TaskSchema().dump(task)
    return {
        "message" : "Task not exists"
    }, 404

# CREATE
@task_bp.route("/person/<int:person_id>/task/", methods=['POST'])
def create_task(person_id):
    data = request.get_json()

    if "title" not in data or "description" not in data :
        return {
            "message" : "Fill up field requirements"
        }, 400
    task = Task(
        title = data["title"], 
        description = data["description"], 
        priority = data.get("priority", "Low"),
        person_id = person_id,
        )
    
    db.session.add(task)
    db.session.commit()

    return TaskSchema().dump(task)

#  UPDATE
@task_bp.route("/person/<int:person_id>/task/<int:task_id>",  methods=['PUT'])
def update_task(person_id, task_id):
    data = request.get_json()
    task = Task.query.get_or_404(task_id)
    if task.person_id == person_id :
        if "title" in data and "priority" in data and "description" in data:
            task.title = data["title"]
            task.priority = data["priority"]
            task.description = data["description"]

            db.session.commit()

            return TaskSchema().dump(task)
        return {
            "message" : "Fill up field requirements"
        }, 400
    return {
        "message" : "Task not exists"
    }, 404

# DELETE
@task_bp.route("/person/<int:person_id>/task/<int:task_id>", methods=['DELETE'])
def delete_task(person_id, task_id):
    task = Task.query.get_or_404(task_id)
    if task.person_id == person_id : 
        db.session.delete(task)
        db.session.commit()

        return {
            "message" : "Task deleted"
        }, 200
    return {
        "message" : "Task not exists"
    }, 404