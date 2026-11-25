from app.my_project.auth.domain.alert_history import AlertHistory
from app import db

class AlertHistoryDAO:
    def find_all(self):
        return AlertHistory.query.all()

    def find_by_id(self, alert_id: int):
        return AlertHistory.query.get(alert_id)

    def create(self, alert: AlertHistory):
        db.session.add(alert)
        db.session.commit()
        return alert

    def update(self, alert_id: int, data: dict):
        alert = self.find_by_id(alert_id)
        if alert:
            alert.watch_id = data.get('watch_id', alert.watch_id)
            alert.alert_type_id = data.get('alert_type_id', alert.alert_type_id)
            alert.alert_message = data.get('alert_message', alert.alert_message)
            db.session.commit()
        return alert

    def delete(self, alert_id: int):
        alert = self.find_by_id(alert_id)
        if alert:
            db.session.delete(alert)
            db.session.commit()
            return True
        return False
