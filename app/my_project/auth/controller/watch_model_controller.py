from flask import request, jsonify
from app import db
from app.my_project.auth.service.watch_model_service import WatchModelService

watch_model_service = WatchModelService()

class WatchModelController:
    @staticmethod
    def get_all():
        return jsonify(watch_model_service.get_all()), 200

    @staticmethod
    def get_by_id(model_id):
        model = watch_model_service.get_by_id(model_id)
        return (jsonify(model), 200) if model else (jsonify({"message": "WatchModel not found"}), 404)

    @staticmethod
    def create():
        try:
            new_model = watch_model_service.create(request.get_json())
            return jsonify(new_model), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(model_id):
        try:
            updated = watch_model_service.update(model_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "WatchModel not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(model_id):
        try:
            deleted = watch_model_service.delete(model_id)
            return (jsonify({"message": "WatchModel deleted"}), 204) if deleted else (jsonify({"message": "WatchModel not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    # Контролер для M:M
    @staticmethod
    def get_features_by_model(model_id):
        features = watch_model_service.get_features_by_model(model_id)
        return jsonify(features), 200
