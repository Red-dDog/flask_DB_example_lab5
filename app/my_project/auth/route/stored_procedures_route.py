from flask import Blueprint
from app.my_project.auth.controller.stored_procedures_controller import StoredProceduresController

sp_bp = Blueprint('sp_bp', __name__, url_prefix='/procedures')

sp_bp.route('/insert-feature', methods=['POST'])(StoredProceduresController.insert_feature)
sp_bp.route('/link-model-feature', methods=['POST'])(StoredProceduresController.link_model_and_feature)
sp_bp.route('/insert-10-noname', methods=['POST'])(StoredProceduresController.insert_10_noname_features)
sp_bp.route('/avg-criticality', methods=['GET'])(StoredProceduresController.get_avg_alert_criticality)
sp_bp.route('/split-features', methods=['POST'])(StoredProceduresController.split_features_randomly)