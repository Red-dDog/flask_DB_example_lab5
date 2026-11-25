from flask import Blueprint
from app.my_project.auth.controller.watch_model_controller import WatchModelController

watch_model_bp = Blueprint('watch_model_bp', __name__, url_prefix='/watch_models')

watch_model_bp.route('', methods=['GET'])(WatchModelController.get_all)
watch_model_bp.route('/<int:model_id>', methods=['GET'])(WatchModelController.get_by_id)
watch_model_bp.route('', methods=['POST'])(WatchModelController.create)
watch_model_bp.route('/<int:model_id>', methods=['PUT'])(WatchModelController.update)
watch_model_bp.route('/<int:model_id>', methods=['DELETE'])(WatchModelController.delete)

# Маршрут для отримання функцій за моделлю годинника (зв'язок M:M)
watch_model_bp.route('/<int:model_id>/features', methods=['GET'])(WatchModelController.get_features_by_model)
