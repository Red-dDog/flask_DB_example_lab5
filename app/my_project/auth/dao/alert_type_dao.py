from app.my_project.auth.domain.alert_type import AlertType
from app import db

class AlertTypeDAO:
    def find_all(self):
        return AlertType.query.all()

    def find_by_id(self, alert_type_id: int):
        return AlertType.query.get(alert_type_id)

    def create(self, alert_type: AlertType):
        db.session.add(alert_type)
        db.session.commit()
        return alert_type

    def update(self, alert_type_id: int, data: dict):
        alert_type = self.find_by_id(alert_type_id)
        if alert_type:
            alert_type.type_name = data.get('type_name', alert_type.type_name)
            alert_type.criticality_level = data.get('criticality_level', alert_type.criticality_level)
            db.session.commit()
        return alert_type

    def delete(self, alert_type_id: int):
        alert_type = self.find_by_id(alert_type_id)
        if alert_type:
            db.session.delete(alert_type)
            db.session.commit()
            return True
        return False
