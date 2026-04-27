from base import db
from base.com.vo.employee_vo import EmplVO
from base.com.vo.department_vo import DeptVO


class EmpDAO:

    def insert_emp(self, emp_vo):
        db.session.add(emp_vo)
        db.session.commit()

    def read_emp_with_category(self):
        return db.session.query(EmplVO, DeptVO).join(
            DeptVO,
            EmplVO.dept_id == DeptVO.dept_id
        ).all()

    def delete_emp(self, emp_id):
        emp = EmplVO.query.get(emp_id)
        db.session.delete(emp)
        db.session.commit()

    def get_emp_by_id(self, emp_id):
        return EmplVO.query.get(emp_id)

    def update_emp(self, emp_vo):
        db.session.merge(emp_vo)
        db.session.commit()

    def get_emp_by_dept_id(self, employee_vo):
        return EmplVO.query.filter_by(dept_id=employee_vo.dept_id).all()

    def get_emp_by_login_id(self, login_id):
        return EmplVO.query.filter_by(login_id=login_id).first()