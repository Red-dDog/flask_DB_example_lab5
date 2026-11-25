from flask import Blueprint
from app.my_project.auth.controller.feature_controller import FeatureController

feature_bp = Blueprint('feature_bp', __name__, url_prefix='/features')

feature_bp.route('', methods=['GET'])(FeatureController.get_all)
feature_bp.route('/<int:feature_id>', methods=['GET'])(FeatureController.get_by_id)
feature_bp.route('', methods=['POST'])(FeatureController.create)
feature_bp.route('/<int:feature_id>', methods=['PUT'])(FeatureController.update)
feature_bp.route('/<int:feature_id>', methods=['DELETE'])(FeatureController.delete)