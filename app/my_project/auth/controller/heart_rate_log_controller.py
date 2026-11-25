from flask import request, jsonify
from app import db
from app.my_project.auth.service.heart_rate_log_service import HeartRateLogService

heart_rate_service = HeartRateLogService()

class HeartRateLogController:
    @staticmethod
    def get_all():
        return jsonify(heart_rate_service.get_all()), 200

    @staticmethod
    def get_by_id(log_id):
        item = heart_rate_service.get_by_id(log_id)
        return (jsonify(item), 200) if item else (jsonify({"message": "HeartRateLog not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(heart_rate_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(log_id):
        try:
            updated = heart_rate_service.update(log_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "HeartRateLog not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(log_id):
        try:
            deleted = heart_rate_service.delete(log_id)
            return (jsonify({"message": "HeartRateLog deleted"}), 204) if deleted else (jsonify({"message": "HeartRateLog not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
