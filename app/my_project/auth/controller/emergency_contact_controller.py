from flask import request, jsonify
from app import db
from app.my_project.auth.service.emergency_contact_service import EmergencyContactService

contact_service = EmergencyContactService()

class EmergencyContactController:
    @staticmethod
    def get_all():
        return jsonify(contact_service.get_all()), 200

    @staticmethod
    def get_by_id(contact_id):
        contact = contact_service.get_by_id(contact_id)
        return (jsonify(contact), 200) if contact else (jsonify({"message": "EmergencyContact not found"}), 404)

    @staticmethod
    def create():
        try:
            return jsonify(contact_service.create(request.get_json())), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(contact_id):
        try:
            updated = contact_service.update(contact_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "EmergencyContact not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(contact_id):
        try:
            deleted = contact_service.delete(contact_id)
            return (jsonify({"message": "EmergencyContact deleted"}), 204) if deleted else (jsonify({"message": "EmergencyContact not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
