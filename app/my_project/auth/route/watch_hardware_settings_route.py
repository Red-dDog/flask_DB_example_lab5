from flask import Blueprint
from app.my_project.auth.controller.watch_hardware_settings_controller import WatchHardwareSettingsController

watch_hardware_settings_bp = Blueprint('watch_hardware_settings_bp', __name__, url_prefix='/watch_hardware_settings')

watch_hardware_settings_bp.route('', methods=['GET'])(WatchHardwareSettingsController.get_all)
watch_hardware_settings_bp.route('/<int:watch_id>', methods=['GET'])(WatchHardwareSettingsController.get_by_id)
watch_hardware_settings_bp.route('', methods=['POST'])(WatchHardwareSettingsController.create)
watch_hardware_settings_bp.route('/<int:watch_id>', methods=['PUT'])(WatchHardwareSettingsController.update)
watch_hardware_settings_bp.route('/<int:watch_id>', methods=['DELETE'])(WatchHardwareSettingsController.delete)
