from flask import request, jsonify
from app import db
from app.my_project.auth.service.feature_service import FeatureService

feature_service = FeatureService()

class FeatureController:
    @staticmethod
    def get_all():
        return jsonify(feature_service.get_all()), 200

    @staticmethod
    def get_by_id(feature_id):
        f = feature_service.get_by_id(feature_id)
        return (jsonify(f), 200) if f else (jsonify({"message": "Feature not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(feature_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(feature_id):
        try:
            updated = feature_service.update(feature_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "Feature not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(feature_id):
        try:
            deleted = feature_service.delete(feature_id)
            return (jsonify({"message": "Feature deleted"}), 204) if deleted else (jsonify({"message": "Feature not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
