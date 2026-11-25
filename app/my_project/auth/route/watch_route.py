from flask import Blueprint
from app.my_project.auth.controller.watch_controller import WatchController

watch_bp = Blueprint('watch_bp', __name__, url_prefix='/watches')

watch_bp.route('', methods=['GET'])(WatchController.get_all)
watch_bp.route('/<int:watch_id>', methods=['GET'])(WatchController.get_by_id)
watch_bp.route('', methods=['POST'])(WatchController.create)
watch_bp.route('/<int:watch_id>', methods=['PUT'])(WatchController.update)
watch_bp.route('/<int:watch_id>', methods=['DELETE'])(WatchController.delete)