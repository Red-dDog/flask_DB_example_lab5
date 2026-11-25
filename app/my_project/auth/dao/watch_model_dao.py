from app.my_project.auth.domain.watch_model import WatchModel
from app import db

class WatchModelDAO:
    def find_all(self):
        return WatchModel.query.all()

    def find_by_id(self, model_id: int):
        return WatchModel.query.get(model_id)

    def create(self, model: WatchModel):
        db.session.add(model)
        db.session.commit()
        return model

    def update(self, model_id: int, data: dict):
        model = self.find_by_id(model_id)
        if model:
            model.brand = data.get('brand', model.brand)
            model.model_name = data.get('model_name', model.model_name)
            db.session.commit()
        return model

    def delete(self, model_id: int):
        model = self.find_by_id(model_id)
        if model:
            db.session.delete(model)
            db.session.commit()
            return True
        return False

    # Метод для зв'язку M:M
    def find_features_by_model(self, model_id: int):
        model = self.find_by_id(model_id)
        if model:
            return model.features
        return []
