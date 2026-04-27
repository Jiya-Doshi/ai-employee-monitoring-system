from base import db
from base.com.vo.login_vo import LoginVO

class EmplVO(db.Model):

    __tablename__ = "emp_table"

    emp_id = db.Column("emp_id", db.Integer, primary_key=True, autoincrement=True)

    full_name = db.Column("full_name", db.String(255), nullable=False)
    #last_name = db.Column("emp_description", db.String(255), nullable=False)
    email = db.Column("email", db.String(255), nullable=True)
    phone_no = db.Column("phone_no", db.String(20), nullable=True)
    emp_code = db.Column("emp_code", db.String(50), nullable=True)
    joining_date = db.Column("joining_date", db.String(50), nullable=True)
    designation = db.Column("designation", db.String(100), nullable=True)

    dept_id = db.Column("dept_id", db.Integer,
                        db.ForeignKey('emp_department.dept_id',
                                      ondelete="CASCADE",
                                      onupdate="CASCADE"),
                        nullable=False)

    login_id = db.Column(
        db.Integer,
        db.ForeignKey(LoginVO.login_id, ondelete='CASCADE', onupdate='CASCADE'),
        nullable=False
    )

    def as_dict(self):
        return {
            "emp_id": self.emp_id,
            "full_name": self.full_name,

            "email": self.email,
            "phone_no": self.phone_no,
            "emp_code": self.emp_code,
            "joining_date": self.joining_date,
            "designation": self.designation,
            "dept_id": self.dept_id
        }

db.create_all()