from flask import request, jsonify
from app import db
from app.my_project.auth.service.location_log_service import LocationLogService

location_service = LocationLogService()

class LocationLogController:
    @staticmethod
    def get_all():
        return jsonify(location_service.get_all()), 200

    @staticmethod
    def get_by_id(log_id):
        item = location_service.get_by_id(log_id)
        return (jsonify(item), 200) if item else (jsonify({"message": "LocationLog not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(location_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(log_id):
        try:
            updated = location_service.update(log_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "LocationLog not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(log_id):
        try:
            deleted = location_service.delete(log_id)
            return (jsonify({"message": "LocationLog deleted"}), 204) if deleted else (jsonify({"message": "LocationLog not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
