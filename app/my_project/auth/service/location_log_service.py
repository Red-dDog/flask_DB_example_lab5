from app.my_project.auth.dao.location_log_dao import LocationLogDAO
from app.my_project.auth.domain.location_log import LocationLog

class LocationLogService:
    def __init__(self):
        self.dao = LocationLogDAO()

    def get_all(self):
        return [l.put_into_dto() for l in self.dao.find_all()]

    def get_by_id(self, log_id: int):
        l = self.dao.find_by_id(log_id)
        return l.put_into_dto() if l else None

    def create(self, data: dict):
        new_log = LocationLog(
            watch_id=data.get('watch_id'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude')
        )
        return self.dao.create(new_log).put_into_dto()

    def update(self, log_id: int, data: dict):
        updated = self.dao.update(log_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, log_id: int):
        return self.dao.delete(log_id)
