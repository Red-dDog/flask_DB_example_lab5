from app import db

class LocationLog(db.Model):
    __tablename__ = 'location_logs'

    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    watch_id = db.Column(db.Integer, db.ForeignKey('watches.id'), nullable=False)
    latitude = db.Column(db.Numeric(9, 6), nullable=False)
    longitude = db.Column(db.Numeric(9, 6), nullable=False)
    recorded_at = db.Column(db.DateTime, server_default=db.func.current_timestamp())

    def put_into_dto(self):
        return {
            "id": self.id,
            "watch_id": self.watch_id,
            "latitude": float(self.latitude) if self.latitude is not None else None,
            "longitude": float(self.longitude) if self.longitude is not None else None,
            "recorded_at": str(self.recorded_at) if self.recorded_at else None
        }
