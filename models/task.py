from extensions import db

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    priority = db.Column(db.String, nullable=False, default="Low")
    completed = db.Column(db.Boolean, nullable=False, default=False)
    person_id = db.Column(db.Integer, db.ForeignKey("persons.id"), nullable=False)

    def __str__(self):
        return self.title