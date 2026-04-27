from base import db
from datetime import datetime


class EmotionVO(db.Model):
    __tablename__ = 'emotion_table'

    emotion_id = db.Column("emotion_id", db.Integer, primary_key=True, autoincrement=True)

    emp_id = db.Column(
        "emp_id",
        db.Integer,
        db.ForeignKey('emp_table.emp_id', ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False
    )

    camera_id = db.Column(
        "camera_id",
        db.Integer,
        db.ForeignKey('camera_table.camera_id', ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False
    )

    dept_id = db.Column(
        "dept_id",
        db.Integer,
        db.ForeignKey('emp_department.dept_id', ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False
    )

    emotion = db.Column("emotion", db.String(100), nullable=False)
    confidence = db.Column("confidence", db.Float, nullable=True)

    created_at = db.Column("created_at", db.DateTime, default=datetime.utcnow)

    def as_dict(self):
        return {
            "emotion_id": self.emotion_id,
            "emp_id": self.emp_id,
            "camera_id": self.camera_id,
            "emotion": self.emotion,
            "confidence": self.confidence,
            "created_at": str(self.created_at)
        }


db.create_all()