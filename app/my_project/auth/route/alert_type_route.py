from flask import Blueprint
from app.my_project.auth.controller.alert_type_controller import AlertTypeController

alert_type_bp = Blueprint('alert_type_bp', __name__, url_prefix='/alert_types')

alert_type_bp.route('', methods=['GET'])(AlertTypeController.get_all)
alert_type_bp.route('/<int:alert_type_id>', methods=['GET'])(AlertTypeController.get_by_id)
alert_type_bp.route('', methods=['POST'])(AlertTypeController.create)
alert_type_bp.route('/<int:alert_type_id>', methods=['PUT'])(AlertTypeController.update)
alert_type_bp.route('/<int:alert_type_id>', methods=['DELETE'])(AlertTypeController.delete)
