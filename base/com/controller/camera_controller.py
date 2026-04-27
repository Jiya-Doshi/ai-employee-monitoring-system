from flask import render_template, request, redirect, jsonify
from base import app
from base.com.dao.camera_dao import CameraDAO
from base.com.vo.camera_vo import CameraVO
from base.com.dao.department_dao import DeptDAO
from base.com.dao.employee_dao import EmpDAO
from base.com.vo.employee_vo import EmplVO


@app.route("/view_camera")
def view_camera():
    camera_dao = CameraDAO()
    camera = camera_dao.read_camera()
    print(camera)
    return render_template("admin/viewCamera.html", camera=camera)


@app.route("/add_camera")
def add_camera():
    dept_dao = DeptDAO()
    department = dept_dao.read_dept()

    return render_template("admin/addCamera.html", department=department)


# ✅ AJAX (same as your previous employee loader)
@app.route("/load_employee_data")
def load_employee_data():
    dept_id = request.args.get("dept_id")

    emp_vo = EmplVO()
    emp_vo.dept_id = dept_id

    emp_dao = EmpDAO()
    data = emp_dao.get_emp_by_dept_id(emp_vo)

    emp_list = [i.as_dict() for i in data]

    return jsonify(emp_list)


@app.route("/insertcamera", methods=['POST'])
def insertcamera():

    emp_id = int(request.form.get("emp_id"))

    camera_dao = CameraDAO()
    existing_camera = camera_dao.get_camera_by_emp_id(emp_id)

    camera_vo = CameraVO()
    camera_vo.camera_name = request.form.get("camera_name")
    camera_vo.camera_code = request.form.get("camera_code")
    camera_vo.dept_id = int(request.form.get("dept_id"))
    camera_vo.emp_id = emp_id

    if existing_camera:
        # ✅ UPDATE instead of insert
        camera_vo.camera_id = existing_camera.camera_id
        camera_dao.update_camera(camera_vo)
    else:
        # ✅ INSERT new
        camera_dao.insert_camera(camera_vo)

    return redirect("/view_camera")
@app.route("/delete_camera")
def delete_camera():
    camera_id = request.args.get("camera_id")

    camera_dao = CameraDAO()
    camera_dao.delete_camera(camera_id)

    return redirect("/view_camera")


@app.route("/edit_camera")
def edit_camera():
    camera_id = request.args.get("camera_id")

    camera_vo = CameraVO()
    camera_vo.camera_id = camera_id

    camera_dao = CameraDAO()
    camera = camera_dao.camera_info(camera_vo)

    dept_dao = DeptDAO()
    department = dept_dao.read_dept()

    emp_vo = EmplVO()
    emp_vo.dept_id = camera.dept_id

    emp_dao = EmpDAO()
    employee = emp_dao.get_emp_by_dept_id(emp_vo)

    return render_template("admin/editCamera.html",
                           camera=camera,
                           department=department,
                           employee=employee)


@app.route("/update_camera", methods=['POST'])
def update_camera():
    camera_id = request.args.get("camera_id")

    camera_name = request.form.get("camera_name")
    camera_code = request.form.get("camera_code")
    dept_id = request.form.get("dept_id")
    emp_id = request.form.get("emp_id")

    camera_vo = CameraVO()
    camera_vo.camera_id = camera_id
    camera_vo.camera_name = camera_name
    camera_vo.camera_code = camera_code
    camera_vo.dept_id = dept_id
    camera_vo.emp_id = emp_id

    camera_dao = CameraDAO()
    camera_dao.update_camera(camera_vo)

    return redirect("/view_camera")