from base import db

class DeptVO(db.Model):

    __tablename__ = "emp_department"

    dept_id = db.Column("dept_id",db.Integer, primary_key=True,autoincrement=True)
    dept_name = db.Column("dept_name",db.String(255), nullable=False)
    dept_type = db.Column("dept_type",db.String(255), nullable=False)

    def as_dict(self):
        return {
            "dept_id": self.dept_id,
            "dept_name": self.dept_name,
            "dept_type": self.dept_type
        }


db.create_all()