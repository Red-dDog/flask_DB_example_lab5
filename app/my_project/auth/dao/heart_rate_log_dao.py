from app.my_project.auth.domain.heart_rate_log import HeartRateLog
from app import db

class HeartRateLogDAO:
    def find_all(self):
        return HeartRateLog.query.all()

    def find_by_id(self, log_id: int):
        return HeartRateLog.query.get(log_id)

    def create(self, log: HeartRateLog):
        db.session.add(log)
        db.session.commit()
        return log

    def update(self, log_id: int, data: dict):
        log = self.find_by_id(log_id)
        if log:
            log.watch_id = data.get('watch_id', log.watch_id)
            log.bpm = data.get('bpm', log.bpm)
            db.session.commit()
        return log

    def delete(self, log_id: int):
        log = self.find_by_id(log_id)
        if log:
            db.session.delete(log)
            db.session.commit()
            return True
        return False
