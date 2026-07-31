from database import db

class Office(db.Model):
    __tablename__ = "offices"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100),
        nullable=False
    )

    full_address = db.Column(
        db.String(255),
        nullable=False
    )

    city_id = db.Column(
        db.Integer,
        db.ForeignKey("cities.id"),
        nullable=False
    )

    city = db.relationship(
        "City",
        back_populates="offices"
    )

    origin_shipments = db.relationship(
        "Shipment",
        foreign_keys="Shipment.origin_office_id",
        backref="origin_office",
        lazy=True
    )

    destination_shipments = db.relationship(
        "Shipment",
        foreign_keys="Shipment.destination_office_id",
        backref="destination_office",
        lazy=True
    )

    def __repr__(self):
        return f"<Office {self.name}>"