from app import db

class EmergencyContact(db.Model):
    __tablename__ = 'emergency_contacts'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    watch_id = db.Column(db.Integer, db.ForeignKey('watches.id'), nullable=False)
    contact_name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)
    relation = db.Column(db.String(50), nullable=True)

    def put_into_dto(self):
        return {
            "id": self.id,
            "watch_id": self.watch_id,
            "contact_name": self.contact_name,
            "phone_number": self.phone_number,
            "relation": self.relation
        }
