from app.my_project.auth.domain.watch_hardware_settings import WatchHardwareSettings
from app import db

class WatchHardwareSettingsDAO:
    def find_all(self):
        return WatchHardwareSettings.query.all()

    def find_by_id(self, watch_id: int):
        return WatchHardwareSettings.query.get(watch_id)

    def create(self, settings: WatchHardwareSettings):
        db.session.add(settings)
        db.session.commit()
        return settings

    def update(self, watch_id: int, data: dict):
        settings = self.find_by_id(watch_id)
        if settings:
            settings.firmware_version = data.get('firmware_version', settings.firmware_version)
            settings.sync_interval_seconds = data.get('sync_interval_seconds', settings.sync_interval_seconds)
            if 'power_saving_mode' in data:
                settings.power_saving_mode = bool(data.get('power_saving_mode'))
            db.session.commit()
        return settings

    def delete(self, watch_id: int):
        settings = self.find_by_id(watch_id)
        if settings:
            db.session.delete(settings)
            db.session.commit()
            return True
        return False
