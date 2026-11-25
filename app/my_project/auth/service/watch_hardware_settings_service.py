from app.my_project.auth.dao.watch_hardware_settings_dao import WatchHardwareSettingsDAO
from app.my_project.auth.domain.watch_hardware_settings import WatchHardwareSettings

class WatchHardwareSettingsService:
    def __init__(self):
        self.dao = WatchHardwareSettingsDAO()

    def get_all(self):
        return [s.put_into_dto() for s in self.dao.find_all()]

    def get_by_id(self, watch_id: int):
        s = self.dao.find_by_id(watch_id)
        return s.put_into_dto() if s else None

    def create(self, data: dict):
        new_settings = WatchHardwareSettings(
            watch_id=data.get('watch_id'),
            firmware_version=data.get('firmware_version'),
            sync_interval_seconds=data.get('sync_interval_seconds', 60),
            power_saving_mode=bool(data.get('power_saving_mode', False))
        )
        return self.dao.create(new_settings).put_into_dto()

    def update(self, watch_id: int, data: dict):
        updated = self.dao.update(watch_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, watch_id: int):
        return self.dao.delete(watch_id)
