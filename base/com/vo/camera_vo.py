from base import db
from base.com.vo.employee_vo import EmplVO
from base.com.vo.department_vo import DeptVO


class CameraVO(db.Model):
    __tablename__ = 'camera_table'

    camera_id = db.Column("camera_id", db.Integer, primary_key=True, autoincrement=True)
    camera_name = db.Column("camera_name", db.String(500), nullable=False)
    camera_code = db.Column("camera_code", db.String(500), nullable=False)

    dept_id = db.Column(
        "dept_id",
        db.Integer,
        db.ForeignKey('emp_department.dept_id', ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False
    )

    emp_id = db.Column(
        "emp_id",
        db.Integer,
        db.ForeignKey('emp_table.emp_id', ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False,
        unique = True
    )

    def as_dict(self):
        return {
            'camera_id': self.camera_id,
            'camera_name': self.camera_name,
            'camera_code': self.camera_code,
            'dept_id': self.dept_id,
            'emp_id': self.emp_id,
        }

db.create_all()