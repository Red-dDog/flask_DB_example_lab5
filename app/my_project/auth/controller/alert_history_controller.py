from flask import request, jsonify
from app import db
from app.my_project.auth.service.alert_history_service import AlertHistoryService

alert_service = AlertHistoryService()

class AlertHistoryController:
    @staticmethod
    def get_all():
        return jsonify(alert_service.get_all()), 200

    @staticmethod
    def get_by_id(alert_id):
        alert = alert_service.get_by_id(alert_id)
        return (jsonify(alert), 200) if alert else (jsonify({"message": "Alert not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(alert_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(alert_id):
        try:
            updated = alert_service.update(alert_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "Alert not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(alert_id):
        try:
            deleted = alert_service.delete(alert_id)
            return (jsonify({"message": "Alert deleted"}), 204) if deleted else (jsonify({"message": "Alert not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
