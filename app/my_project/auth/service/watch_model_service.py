from app.my_project.auth.dao.watch_model_dao import WatchModelDAO
from app.my_project.auth.domain.watch_model import WatchModel

class WatchModelService:
    def __init__(self):
        self.watch_model_dao = WatchModelDAO()

    def get_all(self):
        return [m.put_into_dto() for m in self.watch_model_dao.find_all()]

    def get_by_id(self, model_id: int):
        m = self.watch_model_dao.find_by_id(model_id)
        return m.put_into_dto() if m else None

    def create(self, data: dict):
        new_model = WatchModel(
            brand=data.get('brand'),
            model_name=data.get('model_name')
        )
        return self.watch_model_dao.create(new_model).put_into_dto()

    def update(self, model_id: int, data: dict):
        updated = self.watch_model_dao.update(model_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, model_id: int):
        return self.watch_model_dao.delete(model_id)

    # Бізнес-логіка для M:M
    def get_features_by_model(self, model_id: int):
        features = self.watch_model_dao.find_features_by_model(model_id)
        return [feature.put_into_dto() for feature in features]
