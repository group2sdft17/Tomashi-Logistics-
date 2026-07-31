from flask import Flask
from database import db
from flask_migrate import Migrate



app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///Tomashi.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(Tomashi, db)


db.init_app(app)

# Import models after db is initialized
from models.vehicle import Vehicle
from models.shipment import Shipment

with app.app_context():
    db.create_all()
    print("Tables created successfully!")

if __name__ == "__main__":
    app.run(debug=True)