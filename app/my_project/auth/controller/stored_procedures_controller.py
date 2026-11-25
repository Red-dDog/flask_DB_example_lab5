from flask import request, jsonify
from app.my_project.auth.service.stored_procedures_service import StoredProceduresService

sp_service = StoredProceduresService()

class StoredProceduresController:
    @staticmethod
    def insert_feature():
        try:
            data = request.get_json()
            sp_service.insert_feature(data)
            return jsonify({"message": "Feature inserted via stored procedure"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def link_model_and_feature():
        try:
            data = request.get_json()
            sp_service.link_model_and_feature(data)
            return jsonify({"message": "Model and feature linked via stored procedure"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def insert_10_noname_features():
        try:
            sp_service.insert_10_noname_features()
            return jsonify({"message": "10 Noname features inserted"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def get_avg_alert_criticality():
        try:
            result = sp_service.get_avg_alert_criticality()
            return jsonify(result), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def split_features_randomly():
        try:
            result = sp_service.split_features_randomly()
            return jsonify(result), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 400