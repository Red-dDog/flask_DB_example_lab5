from app.my_project.auth.dao.heart_rate_log_dao import HeartRateLogDAO
from app.my_project.auth.domain.heart_rate_log import HeartRateLog

class HeartRateLogService:
    def __init__(self):
        self.dao = HeartRateLogDAO()

    def get_all(self):
        return [h.put_into_dto() for h in self.dao.find_all()]

    def get_by_id(self, log_id: int):
        h = self.dao.find_by_id(log_id)
        return h.put_into_dto() if h else None

    def create(self, data: dict):
        new_log = HeartRateLog(
            watch_id=data.get('watch_id'),
            bpm=data.get('bpm')
        )
        return self.dao.create(new_log).put_into_dto()

    def update(self, log_id: int, data: dict):
        updated = self.dao.update(log_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, log_id: int):
        return self.dao.delete(log_id)
