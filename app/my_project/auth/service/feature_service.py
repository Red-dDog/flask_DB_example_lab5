from app.my_project.auth.dao.feature_dao import FeatureDAO
from app.my_project.auth.domain.feature import Feature

class FeatureService:
    def __init__(self):
        self.dao = FeatureDAO()

    def get_all(self):
        return [f.put_into_dto() for f in self.dao.find_all()]

    def get_by_id(self, feature_id: int):
        f = self.dao.find_by_id(feature_id)
        return f.put_into_dto() if f else None

    def create(self, data: dict):
        new_f = Feature(
            feature_name=data.get('feature_name'),
            description=data.get('description')
        )
        return self.dao.create(new_f).put_into_dto()

    def update(self, feature_id: int, data: dict):
        updated = self.dao.update(feature_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, feature_id: int):
        return self.dao.delete(feature_id)