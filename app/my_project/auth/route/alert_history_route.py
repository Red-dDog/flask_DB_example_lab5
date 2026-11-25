from flask import Blueprint
from app.my_project.auth.controller.alert_history_controller import AlertHistoryController

alert_history_bp = Blueprint('alert_history_bp', __name__, url_prefix='/alerts')

alert_history_bp.route('', methods=['GET'])(AlertHistoryController.get_all)
alert_history_bp.route('/<int:alert_id>', methods=['GET'])(AlertHistoryController.get_by_id)
alert_history_bp.route('', methods=['POST'])(AlertHistoryController.create)
alert_history_bp.route('/<int:alert_id>', methods=['PUT'])(AlertHistoryController.update)
alert_history_bp.route('/<int:alert_id>', methods=['DELETE'])(AlertHistoryController.delete)
