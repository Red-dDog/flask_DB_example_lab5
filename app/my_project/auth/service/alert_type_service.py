from app.my_project.auth.dao.alert_type_dao import AlertTypeDAO
from app.my_project.auth.domain.alert_type import AlertType

class AlertTypeService:
    def __init__(self):
        self.dao = AlertTypeDAO()

    def get_all(self):
        return [a.put_into_dto() for a in self.dao.find_all()]

    def get_by_id(self, alert_type_id: int):
        a = self.dao.find_by_id(alert_type_id)
        return a.put_into_dto() if a else None

    def create(self, data: dict):
        new_item = AlertType(
            type_name=data.get('type_name'),
            criticality_level=data.get('criticality_level')
        )
        return self.dao.create(new_item).put_into_dto()

    def update(self, alert_type_id: int, data: dict):
        updated = self.dao.update(alert_type_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, alert_type_id: int):
        return self.dao.delete(alert_type_id)
