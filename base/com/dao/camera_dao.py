from base import db
from base.com.vo.camera_vo import CameraVO
from base.com.vo.employee_vo import EmplVO
from base.com.vo.department_vo import DeptVO


class CameraDAO():

    def get_camera_by_emp_id(self, emp_id):
        return CameraVO.query.filter_by(emp_id=emp_id).first()

    def insert_camera(self, camera_vo):
        db.session.add(camera_vo)
        db.session.commit()

    def read_camera(self):
        return db.session.query(CameraVO, EmplVO, DeptVO).join(
            EmplVO, CameraVO.emp_id == EmplVO.emp_id
        ).join(
            DeptVO, CameraVO.dept_id == DeptVO.dept_id
        ).all()

    def delete_camera(self, camera_id):
        data = CameraVO.query.get(camera_id)
        db.session.delete(data)
        db.session.commit()

    def camera_info(self, camera_vo):
        return CameraVO.query.get(camera_vo.camera_id)

    def update_camera(self, camera_vo):
        db.session.merge(camera_vo)
        db.session.commit()

    def get_camera_by_emp(self, camera_vo):
        return CameraVO.query.filter_by(emp_id=camera_vo.emp_id).all()