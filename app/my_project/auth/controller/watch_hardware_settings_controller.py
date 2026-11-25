from flask import request, jsonify
from app import db
from app.my_project.auth.service.watch_hardware_settings_service import WatchHardwareSettingsService

settings_service = WatchHardwareSettingsService()

class WatchHardwareSettingsController:
    @staticmethod
    def get_all():
        return jsonify(settings_service.get_all()), 200

    @staticmethod
    def get_by_id(watch_id):
        item = settings_service.get_by_id(watch_id)
        return (jsonify(item), 200) if item else (jsonify({"message": "WatchHardwareSettings not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(settings_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(watch_id):
        try:
            updated = settings_service.update(watch_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "WatchHardwareSettings not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(watch_id):
        try:
            deleted = settings_service.delete(watch_id)
            return (jsonify({"message": "WatchHardwareSettings deleted"}), 204) if deleted else (jsonify({"message": "WatchHardwareSettings not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
