from flask import Blueprint
from app.my_project.auth.controller.heart_rate_log_controller import HeartRateLogController

heart_rate_log_bp = Blueprint('heart_rate_log_bp', __name__, url_prefix='/heart_rate_logs')

heart_rate_log_bp.route('', methods=['GET'])(HeartRateLogController.get_all)
heart_rate_log_bp.route('/<int:log_id>', methods=['GET'])(HeartRateLogController.get_by_id)
heart_rate_log_bp.route('', methods=['POST'])(HeartRateLogController.create)
heart_rate_log_bp.route('/<int:log_id>', methods=['PUT'])(HeartRateLogController.update)
heart_rate_log_bp.route('/<int:log_id>', methods=['DELETE'])(HeartRateLogController.delete)
