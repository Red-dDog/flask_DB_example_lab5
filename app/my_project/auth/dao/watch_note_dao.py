from app.my_project.auth.domain.watch_note import WatchNote
from app import db

class WatchNoteDAO:
    def find_all(self):
        return WatchNote.query.all()

    def find_by_id(self, note_id: int):
        return WatchNote.query.get(note_id)

    def create(self, note: WatchNote):
        db.session.add(note)
        db.session.commit()
        return note

    def update(self, note_id: int, data: dict):
        note = self.find_by_id(note_id)
        if note:
            note.watch_id = data.get('watch_id', note.watch_id)
            note.note_text = data.get('note_text', note.note_text)
            db.session.commit()
        return note

    def delete(self, note_id: int):
        note = self.find_by_id(note_id)
        if note:
            db.session.delete(note)
            db.session.commit()
            return True
        return False