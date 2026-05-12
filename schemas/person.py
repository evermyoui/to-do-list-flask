from extensions import ma
from models.person import Person
from schemas.task import TaskSchema

class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person
    tasks = ma.Nested(TaskSchema, many=True)