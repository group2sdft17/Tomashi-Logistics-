from database import db

class Claim(db.Model):
    __tablename__ = 'claims'

    id = db.Column(db.Integer, primary_key=True)
    package_id = db.Column(db.Integer, db.Foreign_key('packages.id'), nullable=False)
    user_id = db.Column(db.Integer, db.Foreign_key('users.id'), nullable=False)
    claim_date = db.Column(db.DateTime, nullable=False)
    verified = db.Column(db.Boolean, default=False, nullable=False)
    notes = db.Column(db.String(500), nullable=True)