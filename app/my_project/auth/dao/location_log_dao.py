from app.my_project.auth.domain.location_log import LocationLog
from app import db

class LocationLogDAO:
    def find_all(self):
        return LocationLog.query.all()

    def find_by_id(self, log_id: int):
        return LocationLog.query.get(log_id)

    def create(self, log: LocationLog):
        db.session.add(log)
        db.session.commit()
        return log

    def update(self, log_id: int, data: dict):
        log = self.find_by_id(log_id)
        if log:
            log.watch_id = data.get('watch_id', log.watch_id)
            log.latitude = data.get('latitude', log.latitude)
            log.longitude = data.get('longitude', log.longitude)
            db.session.commit()
        return log

    def delete(self, log_id: int):
        log = self.find_by_id(log_id)
        if log:
            db.session.delete(log)
            db.session.commit()
            return True
        return False
