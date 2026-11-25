from app.my_project.auth.dao.alert_history_dao import AlertHistoryDAO
from app.my_project.auth.domain.alert_history import AlertHistory

class AlertHistoryService:
    def __init__(self):
        self.dao = AlertHistoryDAO()

    def get_all(self):
        return [a.put_into_dto() for a in self.dao.find_all()]

    def get_by_id(self, alert_id: int):
        a = self.dao.find_by_id(alert_id)
        return a.put_into_dto() if a else None

    def create(self, data: dict):
        new_alert = AlertHistory(
            watch_id=data.get('watch_id'),
            alert_type_id=data.get('alert_type_id'),
            alert_message=data.get('alert_message')
        )
        return self.dao.create(new_alert).put_into_dto()

    def update(self, alert_id: int, data: dict):
        updated = self.dao.update(alert_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, alert_id: int):
        return self.dao.delete(alert_id)
