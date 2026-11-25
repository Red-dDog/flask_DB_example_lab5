from app import db

class WatchHardwareSettings(db.Model):
    __tablename__ = 'watch_hardware_settings'

    watch_id = db.Column(db.Integer, db.ForeignKey('watches.id'), primary_key=True)
    firmware_version = db.Column(db.String(20), nullable=False)
    sync_interval_seconds = db.Column(db.Integer, default=60)
    power_saving_mode = db.Column(db.Boolean, default=False)

    def put_into_dto(self):
        return {
            "watch_id": self.watch_id,
            "firmware_version": self.firmware_version,
            "sync_interval_seconds": self.sync_interval_seconds,
            "power_saving_mode": bool(self.power_saving_mode)
        }
