from flask import Blueprint
from app.my_project.auth.controller.watch_note_controller import WatchNoteController

watch_note_bp = Blueprint('watch_note_bp', __name__, url_prefix='/watch_notes')

watch_note_bp.route('', methods=['GET'])(WatchNoteController.get_all)
watch_note_bp.route('/<int:note_id>', methods=['GET'])(WatchNoteController.get_by_id)
watch_note_bp.route('', methods=['POST'])(WatchNoteController.create)
watch_note_bp.route('/<int:note_id>', methods=['PUT'])(WatchNoteController.update)
watch_note_bp.route('/<int:note_id>', methods=['DELETE'])(WatchNoteController.delete)