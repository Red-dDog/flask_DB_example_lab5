from flask import request, jsonify
from app import db
from app.my_project.auth.service.alert_type_service import AlertTypeService

alert_type_service = AlertTypeService()

class AlertTypeController:
    @staticmethod
    def get_all():
        return jsonify(alert_type_service.get_all()), 200

    @staticmethod
    def get_by_id(alert_type_id):
        item = alert_type_service.get_by_id(alert_type_id)
        return (jsonify(item), 200) if item else (jsonify({"message": "AlertType not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(alert_type_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(alert_type_id):
        try:
            updated = alert_type_service.update(alert_type_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "AlertType not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(alert_type_id):
        try:
            deleted = alert_type_service.delete(alert_type_id)
            return (jsonify({"message": "AlertType deleted"}), 204) if deleted else (jsonify({"message": "AlertType not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
