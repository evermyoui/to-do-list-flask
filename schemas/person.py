from extensions import ma
from models.person import Person

class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person