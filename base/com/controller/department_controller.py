from flask import render_template,request,redirect
from pymysql.err import error_map

from base import app
from base.com.vo.department_vo import DeptVO
from base.com.dao.department_dao import DeptDAO



@app.route('/add_dept')
def add_dept():
    try:
        return render_template("admin/addDepartment.html")
    except Exception as e:
        print("Error in add_dept ",e)
        return render_template("admin/error.html",error_msg="Unable to load add department")


@app.route('/add_info_dept', methods=['POST'])
def add_info_dept():
    try:
        dname = request.form.get('dname')
        dtype = request.form.get('dtype')

        dept_vo = DeptVO()
        dept_vo.dept_name = dname
        dept_vo.dept_type = dtype

        dept_dao = DeptDAO()
        dept_dao.add_info_dept(dept_vo)

        return redirect('/view_dept')

    except Exception as e:
        print("Error in add_info_dept ",e)
        return redirect("admin/error.html",error_msg = "Failed to add department")


@app.route('/view_dept')
def view_dept():

    try:
        dept_dao = DeptDAO()
        dept_list = dept_dao.read_dept()
        final_data = [i.as_dict() for i in dept_list]
        return render_template("admin/viewDepartment.html",final_data=final_data)

    except Exception as e:
        print("Error in view_dept ",e)
        return redirect("admin/error.html",error_msg="Unable to load department List")

@app.route('/deletedept',methods=['GET'])
def delete_category():
    try:
        id = request.args.get('dept_id')
        dept_dao = DeptDAO()
        dept_dao.delete_del(id)

        return redirect("/view_dept")
    except Exception as e:
        print("Error in delete_dept ",e)
        return redirect("admin/error.html",error_msg="Failed to delete department")


@app.route("/editdept",methods=['GET'])
def edit_dept():
    try:
        dept_id = request.args.get('dept_id')

        dept_dao = DeptDAO()
        dept  = dept_dao.get_dept_by_id(dept_id)

        return render_template("admin/editDepartment.html",dept = dept)

    except Exception as e:
        print("Error in edit_dept ",e)
        return redirect("admin/error.html",error_msg="Unable to load Edit page")



@app.route("/update_dept",methods=['POST'])
def update_dept():


    try:

        demoid = request.form.get('dept_id')
        dname = request.form.get('dept_name')
        dtype = request.form.get('dept_type')

        dept_vo = DeptVO()
        dept_vo.dept_id = demoid
        dept_vo.dept_name = dname
        dept_vo.dept_type = dtype

        dept_dao = DeptDAO()
        dept_dao.update_dept(dept_vo)

        return redirect("/view_dept")

    except Exception as e:
        print("Error in update_dept ",e)
        return render_template("admin/error.html",error_msg="Failed to update department")