from flask_sqlalchemy import SQLAlchemy
import requests

db = SQLAlchemy()

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    userId = db.Column(db.Integer)
    title = db.Column(db.String(200))
    completed = db.Column(db.Boolean)

def fill():
    url = "https://jsonplaceholder.typicode.com/todos"
    response = requests.get(url)
    data = response.json()

    for item in data:
        usuario = Usuario(
            id=item["id"],
            userId=item["userId"],
            title=item["title"],
            completed=item["completed"]
        )
        db.session.add(usuario)

    db.session.commit()

def title_completed_count(userId):
    return Usuario.query.filter_by(userId=userId, completed=True).count()