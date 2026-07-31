from database import db


class Cities(db.Model):
    __tablename__ = "cities"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    country_id = db.Column(db.Integer, db.Foreign_key('cities.id'), nullable = False)

    offices = db.relationship(
        "Office",
        back_populates="city",
        lazy=True
    )

    def __repr__(self):
        return f"<City {self.name}>"