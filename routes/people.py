from flask import Blueprint, request
from schemas.person import PersonSchema
from models.person import Person
from extensions import db

people_bp = Blueprint("people", __name__)

@people_bp.route("/people")
def all_people():
    people = Person.query.all()
    return PersonSchema(many=True).dump(people)

@people_bp.route("/people", methods =['POST'])
def create_person():
    data = request.get_json()
    person = Person(name=data["name"], email=data["email"])
    db.session.add(person)
    db.session.commit()
    return PersonSchema().dump(person)

@people_bp.route("/people/<int:id>")
def get_person(id):
    person = Person.query.get_or_404(id)
    return PersonSchema().dump(person)