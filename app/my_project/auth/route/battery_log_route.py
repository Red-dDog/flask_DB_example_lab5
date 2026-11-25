from flask import Blueprint
from app.my_project.auth.controller.battery_log_controller import BatteryLogController

battery_log_bp = Blueprint('battery_log_bp', __name__, url_prefix='/battery_logs')

battery_log_bp.route('', methods=['GET'])(BatteryLogController.get_all)
battery_log_bp.route('/<int:log_id>', methods=['GET'])(BatteryLogController.get_by_id)
battery_log_bp.route('', methods=['POST'])(BatteryLogController.create)
battery_log_bp.route('/<int:log_id>', methods=['PUT'])(BatteryLogController.update)
battery_log_bp.route('/<int:log_id>', methods=['DELETE'])(BatteryLogController.delete)
