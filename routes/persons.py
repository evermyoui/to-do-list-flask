from flask import Blueprint, request
from schemas.person import PersonSchema
from models.person import Person
from extensions import db

person_bp = Blueprint("person", __name__)

@person_bp.route("/person")
def all_person():
    person = Person.query.all()
    return PersonSchema(many=True).dump(person)

@person_bp.route("/person", methods =['POST'])
def create_person():
    data = request.get_json()
    
    if "name" not in data or "email" not in data :
        return {
            "message" : "Fill up field requirements"
        }, 400
    
    person = Person(name=data["name"], email=data["email"])
    db.session.add(person)
    db.session.commit()
    return PersonSchema().dump(person)

@person_bp.route("/person/<int:id>")
def get_person(id):
    person = Person.query.get_or_404(id)
    return PersonSchema().dump(person)

@person_bp.route("/person/<int:id>", methods=['PUT'])
def update_person(id):
    data = request.get_json()

    if "name" not in data or "email" not in data :
        return {
            "message" : "Fill up field requirements"
        }, 400

    person = Person.query.get_or_404(id)

    person.name = data["name"]
    person.email = data["email"]

    db.session.commit()

    return PersonSchema().dump(person)

@person_bp.route("/person/<int:id>", methods=['DELETE'])
def delete_person(id):
    person = Person.query.get_or_404(id)

    db.session.delete(person)
    db.session.commit()

    return {
        "message" : "Person deleted"
    }, 200