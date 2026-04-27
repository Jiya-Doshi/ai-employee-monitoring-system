from base import db
from datetime import datetime


class DrowsinessVO(db.Model):
    __tablename__ = 'drowsiness_table'

    drowsiness_id = db.Column("drowsiness_id", db.Integer, primary_key=True, autoincrement=True)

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

    status = db.Column("status", db.String(50), nullable=False)  # ALERT / NORMAL
    ear_value = db.Column("ear_value", db.Float, nullable=True)

    created_at = db.Column("created_at", db.DateTime, default=datetime.utcnow)


    def as_dict(self):
        return {
            "drowsiness_id": self.drowsiness_id,
            "emp_id": self.emp_id,
            "camera_id": self.camera_id,
            "status": self.status,
            "ear_value": self.ear_value,
            "created_at": str(self.created_at)
        }


db.create_all()