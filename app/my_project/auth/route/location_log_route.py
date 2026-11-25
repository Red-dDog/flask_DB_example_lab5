from flask import Blueprint
from app.my_project.auth.controller.location_log_controller import LocationLogController

location_log_bp = Blueprint('location_log_bp', __name__, url_prefix='/location_logs')

location_log_bp.route('', methods=['GET'])(LocationLogController.get_all)
location_log_bp.route('/<int:log_id>', methods=['GET'])(LocationLogController.get_by_id)
location_log_bp.route('', methods=['POST'])(LocationLogController.create)
location_log_bp.route('/<int:log_id>', methods=['PUT'])(LocationLogController.update)
location_log_bp.route('/<int:log_id>', methods=['DELETE'])(LocationLogController.delete)
