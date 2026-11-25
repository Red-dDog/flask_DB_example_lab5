from app.my_project.auth.dao.watch_dao import WatchDAO
from app.my_project.auth.domain.watch import Watch

class WatchService:
    def __init__(self):
        self.dao = WatchDAO()

    def get_all(self):
        return [w.put_into_dto() for w in self.dao.find_all()]

    def get_by_id(self, watch_id: int):
        w = self.dao.find_by_id(watch_id)
        return w.put_into_dto() if w else None

    def create(self, data: dict):
        new_watch = Watch(
            serial_number=data.get('serial_number'),
            model_id=data.get('model_id'),
            owner_id=data.get('owner_id'),
            wearer_id=data.get('wearer_id'),
            home_address_id=data.get('home_address_id')
        )
        return self.dao.create(new_watch).put_into_dto()

    def update(self, watch_id: int, data: dict):
        updated = self.dao.update(watch_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, watch_id: int):
        return self.dao.delete(watch_id)