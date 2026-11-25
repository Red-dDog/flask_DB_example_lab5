from app import db

class HeartRateLog(db.Model):
    __tablename__ = 'heart_rate_logs'

    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    watch_id = db.Column(db.Integer, db.ForeignKey('watches.id'), nullable=False)
    bpm = db.Column(db.Integer, nullable=False)
    recorded_at = db.Column(db.DateTime, server_default=db.func.current_timestamp())

    def put_into_dto(self):
        return {
            "id": self.id,
            "watch_id": self.watch_id,
            "bpm": self.bpm,
            "recorded_at": str(self.recorded_at) if self.recorded_at else None
        }
