from app import db

class WatchNote(db.Model):
    __tablename__ = 'watch_notes'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    watch_id = db.Column(db.Integer, nullable=False)  # Без db.ForeignKey — цілісність контролюють тригери
    note_text = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.current_timestamp())

    def put_into_dto(self):
        return {
            "id": self.id,
            "watch_id": self.watch_id,
            "note_text": self.note_text,
            "created_at": str(self.created_at) if self.created_at else None
        }