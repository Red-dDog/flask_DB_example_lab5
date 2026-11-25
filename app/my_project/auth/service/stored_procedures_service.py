from app.my_project.auth.dao.stored_procedures_dao import StoredProceduresDAO

class StoredProceduresService:
    def __init__(self):
        self.dao = StoredProceduresDAO()

    def insert_feature(self, data: dict):
        self.dao.insert_feature(data.get("feature_name"), data.get("description"))

    def link_model_and_feature(self, data: dict):
        self.dao.link_model_and_feature(
            data.get("brand"),
            data.get("model_name"),
            data.get("feature_name")
        )

    def insert_10_noname_features(self):
        self.dao.insert_10_noname_features()

    def get_avg_alert_criticality(self):
        return {"avg_criticality_level": self.dao.get_avg_alert_criticality()}

    def split_features_randomly(self):
        return self.dao.split_features_randomly()