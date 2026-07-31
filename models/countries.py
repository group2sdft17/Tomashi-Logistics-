from database import db
from metadata import MetaData

class country (db.Model)
    __tablename__ = 'countries'


    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), unique=True, nullable=False )


