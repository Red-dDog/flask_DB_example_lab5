from flask import Blueprint
from app.my_project.auth.controller.emergency_contact_controller import EmergencyContactController

emergency_contact_bp = Blueprint('emergency_contact_bp', __name__, url_prefix='/emergency_contacts')

emergency_contact_bp.route('', methods=['GET'])(EmergencyContactController.get_all)
emergency_contact_bp.route('/<int:contact_id>', methods=['GET'])(EmergencyContactController.get_by_id)
emergency_contact_bp.route('', methods=['POST'])(EmergencyContactController.create)
emergency_contact_bp.route('/<int:contact_id>', methods=['PUT'])(EmergencyContactController.update)
emergency_contact_bp.route('/<int:contact_id>', methods=['DELETE'])(EmergencyContactController.delete)
