from flask import request, jsonify
from app import db
from app.my_project.auth.service.user_service import UserService

user_service = UserService()

class UserController:
    @staticmethod
    def get_all_users():
        return jsonify(user_service.get_all_users()), 200

    @staticmethod
    def get_user(user_id):
        user = user_service.get_user_by_id(user_id)
        if user:
            return jsonify(user), 200
        return jsonify({"message": "User not found"}), 404

    @staticmethod
    def create_user():
        try:
            data = request.get_json()
            new_user = user_service.create_user(data)
            return jsonify(new_user), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def update_user(user_id):
        try:
            data = request.get_json()
            updated_user = user_service.update_user(user_id, data)
            if updated_user:
                return jsonify(updated_user), 200
            return jsonify({"message": "User not found"}), 404
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def delete_user(user_id):
        try:
            deleted = user_service.delete_user(user_id)
            if deleted:
                return jsonify({"message": "User deleted"}), 204
            return jsonify({"message": "User not found"}), 404
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": str(e)}), 400
