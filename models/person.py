from extensions import db

class Person(db.Model):
    __tablename__ = "persons"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    tasks = db.relationship("Task", backref="person")

    def __str__(self):
        return self.name