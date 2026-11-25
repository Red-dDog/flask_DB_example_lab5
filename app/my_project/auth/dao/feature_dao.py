from app.my_project.auth.domain.feature import Feature
from app import db

class FeatureDAO:
    def find_all(self):
        return Feature.query.all()

    def find_by_id(self, feature_id: int):
        return Feature.query.get(feature_id)

    def create(self, feature: Feature):
        db.session.add(feature)
        db.session.commit()
        return feature

    def update(self, feature_id: int, data: dict):
        feature = self.find_by_id(feature_id)
        if feature:
            feature.feature_name = data.get('feature_name', feature.feature_name)
            feature.description = data.get('description', feature.description)
            db.session.commit()
        return feature

    def delete(self, feature_id: int):
        feature = self.find_by_id(feature_id)
        if feature:
            db.session.delete(feature)
            db.session.commit()
            return True
        return False