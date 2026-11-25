from app.my_project.auth.dao.watch_note_dao import WatchNoteDAO
from app.my_project.auth.domain.watch_note import WatchNote

class WatchNoteService:
    def __init__(self):
        self.dao = WatchNoteDAO()

    def get_all(self):
        return [n.put_into_dto() for n in self.dao.find_all()]

    def get_by_id(self, note_id: int):
        n = self.dao.find_by_id(note_id)
        return n.put_into_dto() if n else None

    def create(self, data: dict):
        new_note = WatchNote(
            watch_id=data.get('watch_id'),
            note_text=data.get('note_text')
        )
        return self.dao.create(new_note).put_into_dto()

    def update(self, note_id: int, data: dict):
        updated = self.dao.update(note_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, note_id: int):
        return self.dao.delete(note_id)