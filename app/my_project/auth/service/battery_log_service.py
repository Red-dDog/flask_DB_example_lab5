from app.my_project.auth.dao.battery_log_dao import BatteryLogDAO
from app.my_project.auth.domain.battery_log import BatteryLog

class BatteryLogService:
    def __init__(self):
        self.dao = BatteryLogDAO()

    def get_all(self):
        return [b.put_into_dto() for b in self.dao.find_all()]

    def get_by_id(self, log_id: int):
        b = self.dao.find_by_id(log_id)
        return b.put_into_dto() if b else None

    def create(self, data: dict):
        new_log = BatteryLog(
            watch_id=data.get('watch_id'),
            battery_level=data.get('battery_level')
        )
        return self.dao.create(new_log).put_into_dto()

    def update(self, log_id: int, data: dict):
        updated = self.dao.update(log_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, log_id: int):
        return self.dao.delete(log_id)
