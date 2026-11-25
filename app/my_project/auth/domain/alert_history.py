from app import db

class AlertHistory(db.Model):
    __tablename__ = 'alert_history'

    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    watch_id = db.Column(db.Integer, db.ForeignKey('watches.id'), nullable=False)
    alert_type_id = db.Column(db.Integer, db.ForeignKey('alert_types.id'), nullable=False)
    alert_message = db.Column(db.Text)
    triggered_at = db.Column(db.DateTime, server_default=db.func.current_timestamp())

    def put_into_dto(self):
        return {
            "id": self.id,
            "watch_id": self.watch_id,
            "alert_type_id": self.alert_type_id,
            "alert_message": self.alert_message,
            "triggered_at": str(self.triggered_at) if self.triggered_at else None
        }
