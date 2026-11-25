from flask import request, jsonify
from app import db
from app.my_project.auth.service.watch_note_service import WatchNoteService

note_service = WatchNoteService()

class WatchNoteController:
    @staticmethod
    def get_all():
        return jsonify(note_service.get_all()), 200

    @staticmethod
    def get_by_id(note_id):
        note = note_service.get_by_id(note_id)
        return (jsonify(note), 200) if note else (jsonify({"message": "Note not found"}), 404)

    @staticmethod
    def create():
        try:
            new_note = note_service.create(request.get_json())
            return jsonify(new_note), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update(note_id):
        try:
            updated = note_service.update(note_id, request.get_json())
            return (jsonify(updated), 200) if updated else (jsonify({"message": "Note not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete(note_id):
        try:
            deleted = note_service.delete(note_id)
            return (jsonify({"message": "Note deleted"}), 204) if deleted else (jsonify({"message": "Note not found"}), 404)
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
