from app.my_project.auth.domain.watch import Watch
from app import db

class WatchDAO:
    def find_all(self):
        return Watch.query.all()

    def find_by_id(self, watch_id: int):
        return Watch.query.get(watch_id)

    def create(self, watch: Watch):
        db.session.add(watch)
        db.session.commit()
        return watch

    def update(self, watch_id: int, data: dict):
        watch = self.find_by_id(watch_id)
        if watch:
            watch.serial_number = data.get('serial_number', watch.serial_number)
            watch.model_id = data.get('model_id', watch.model_id)
            watch.owner_id = data.get('owner_id', watch.owner_id)
            watch.wearer_id = data.get('wearer_id', watch.wearer_id)
            watch.home_address_id = data.get('home_address_id', watch.home_address_id)
            db.session.commit()
        return watch

    def delete(self, watch_id: int):
        watch = self.find_by_id(watch_id)
        if watch:
            db.session.delete(watch)
            db.session.commit()
            return True
        return False