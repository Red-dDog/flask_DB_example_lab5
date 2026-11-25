from app.my_project.auth.domain.battery_log import BatteryLog
from app import db

class BatteryLogDAO:
    def find_all(self):
        return BatteryLog.query.all()

    def find_by_id(self, log_id: int):
        return BatteryLog.query.get(log_id)

    def create(self, log: BatteryLog):
        db.session.add(log)
        db.session.commit()
        return log

    def update(self, log_id: int, data: dict):
        log = self.find_by_id(log_id)
        if log:
            log.watch_id = data.get('watch_id', log.watch_id)
            log.battery_level = data.get('battery_level', log.battery_level)
            db.session.commit()
        return log

    def delete(self, log_id: int):
        log = self.find_by_id(log_id)
        if log:
            db.session.delete(log)
            db.session.commit()
            return True
        return False
