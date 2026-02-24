from inspin import database, app
from inspin.models import User, Photo

with app.app_context():
    database.create_all()