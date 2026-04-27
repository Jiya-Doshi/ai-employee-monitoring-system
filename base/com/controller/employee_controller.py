from flask import render_template, request, redirect
from base import app
from base.com.vo.employee_vo import EmplVO
from base.com.dao.employee_dao import EmpDAO
from base.com.dao.department_dao import DeptDAO
from base.com.vo.login_vo import LoginVO
from base.com.dao.login_dao import LoginDAO



@app.route('/add_emp')
def load_subcategory():
    try:
        dept_dao = DeptDAO()
        dept_list = dept_dao.read_dept()

        # ✅ FETCH USERS (ONLY ROLE = USER)
        login_dao = LoginDAO()
        users = LoginVO.query.filter_by(login_role='user').all()

        return render_template(
            "admin/addEmployee.html",
            dept_list=dept_list,
            users=users   # 👈 send to frontend
        )

    except Exception as e:
        print("Error in load_subcategory", e)
        return render_template("admin/error.html",
                               error_msg="Failed to load add employee")

@app.route('/insert_emp', methods=['POST'])
def insert_emp():
    try:
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        phone_no = request.form.get('phone_no')
        emp_code = request.form.get('emp_code')
        joining_date = request.form.get('joining_date')
        designation = request.form.get('designation')
        dept_id = request.form.get('dept_id')

        # ✅ GET login_id FROM DROPDOWN
        login_id = request.form.get('login_id')

        # ✅ CREATE EMPLOYEE ONLY
        emp_vo = EmplVO()
        emp_vo.full_name = full_name
        emp_vo.email = email
        emp_vo.phone_no = phone_no
        emp_vo.emp_code = emp_code
        emp_vo.joining_date = joining_date
        emp_vo.designation = designation
        emp_vo.dept_id = dept_id
        emp_vo.login_id = login_id

        emp_dao = EmpDAO()
        emp_dao.insert_emp(emp_vo)

        return redirect("/view_emp")

    except Exception as e:
        print("Error in insert_emp", e)
        return render_template("admin/error.html",
                               error_msg="Failed to add employee")
@app.route('/view_emp')
def view_emp():
    try:
        emp_dao = EmpDAO()
        dept_list = emp_dao.read_emp_with_category()

        return render_template("admin/viewEmployee.html",data=dept_list)
    except Exception as e:
        print("Error in view_emp", e)
        return render_template("admin/error.html",error_msg="Failed to view employee")



@app.route('/delete_emp', methods=['GET'])
def delete_emp():

    try:

        emp_id = request.args.get('emp_id')

        emp_dao = EmpDAO()
        emp_dao.delete_emp(emp_id)

        return redirect('/view_emp')
    except Exception as e:
        print("Error in delete_emp", e)
        return render_template("admin/error.html",error_msg="Failed to delete employee")



@app.route('/edit_emp', methods=['GET'])
def edit_emp():

    try:
        emp_id = request.args.get('emp_id')

        emp_dao = EmpDAO()
        emp = emp_dao.get_emp_by_id(emp_id)

        dept_list = DeptDAO().read_dept()

        return render_template("admin/editEmployee.html", emp=emp, dept_list=dept_list)

    except Exception as e:
        print("Error in edit_emp", e)
        return render_template("admin/error.html",error_msg="Failed to edit Employee")


@app.route('/update_emp', methods=['POST'])
def update_emp():
    try:
        emp_id = request.args.get('emp_id')

        # Get all form fields
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        phone_no = request.form.get('phone_no')
        emp_code = request.form.get('emp_code')
        joining_date = request.form.get('joining_date')
        designation = request.form.get('designation')
        dept_id = request.form.get('dept_id')

        # Create VO and set values
        emp_vo = EmplVO()
        emp_vo.emp_id = emp_id
        emp_vo.full_name = full_name
        emp_vo.email = email
        emp_vo.phone_no = phone_no
        emp_vo.emp_code = emp_code
        emp_vo.joining_date = joining_date
        emp_vo.designation = designation
        emp_vo.dept_id = dept_id

        # Update DB
        emp_dao = EmpDAO()
        emp_dao.update_emp(emp_vo)

        return redirect('/view_emp')

    except Exception as e:
        print("Error in update_emp", e)
        return render_template("admin/error.html", error_msg="Failed to update Employee")

