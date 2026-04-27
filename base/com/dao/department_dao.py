from base import db
from base.com.vo.department_vo import DeptVO

class DeptDAO:

    def add_info_dept(self, dept_vo):
        db.session.add(dept_vo)
        db.session.commit()



    def read_dept(self):
        return DeptVO.query.all()

    def delete_del(self, id):
        dept = DeptVO.query.get(id)
        db.session.delete(dept)
        db.session.commit()


    def get_dept_by_id(self, id):
        return DeptVO.query.filter_by(dept_id=id).first()

    def update_dept(self, dept_vo):
        db.session.merge(dept_vo)
        db.session.commit()

