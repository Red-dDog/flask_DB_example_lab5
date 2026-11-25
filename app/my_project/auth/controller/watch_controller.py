from flask import request, jsonify
from app import db
from app.my_project.auth.service.watch_service import WatchService

watch_service = WatchService()

class WatchController:
    @staticmethod
    def get_all():
        return jsonify(watch_service.get_all()), 200

    @staticmethod
    def get_by_id(watch_id):
        watch = watch_service.get_by_id(watch_id)
        return (jsonify(watch), 200) if watch else (jsonify({"message": "Watch not found"}), 404)

    @staticmethod
    def create():
        try:
            new_watch = watch_service.create(request.get_json())
            return jsonify(new_watch), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(watch_id):
        try:
            updated = watch_service.update(watch_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "Watch not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(watch_id):
        try:
            deleted = watch_service.delete(watch_id)
            return (jsonify({"message": "Watch deleted"}), 204) if deleted else (jsonify({"message": "Watch not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
