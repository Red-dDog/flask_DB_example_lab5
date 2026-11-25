from app import db

class AlertType(db.Model):
    __tablename__ = 'alert_types'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    type_name = db.Column(db.String(50), unique=True, nullable=False)
    criticality_level = db.Column(db.Integer, nullable=False)

    def put_into_dto(self):
        return {
            "id": self.id,
            "type_name": self.type_name,
            "criticality_level": self.criticality_level
        }
