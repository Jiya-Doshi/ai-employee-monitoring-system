from base import db
from base.com.vo.drowsiness_vo import DrowsinessVO


class DrowsinessDAO:

    # INSERT
    def insert_drowsiness(self, drowsiness_vo):
        db.session.add(drowsiness_vo)
        db.session.commit()

    # GET ALL
    def view_drowsiness(self):
        return DrowsinessVO.query.all()

    # GET BY EMPLOYEE
    def view_by_emp(self, emp_id):
        return DrowsinessVO.query.filter_by(emp_id=emp_id).all()

    # GET BY DEPARTMENT
    def view_by_dept(self, dept_id):
        return DrowsinessVO.query.filter_by(dept_id=dept_id).all()

    # GET ALERT ONLY
    def view_alerts(self):
        return DrowsinessVO.query.filter_by(status="ALERT").all()