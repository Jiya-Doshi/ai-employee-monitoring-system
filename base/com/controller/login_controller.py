from flask import render_template, request, redirect, session
from base import app
from base.com.dao.login_dao import LoginDAO
from base.com.vo.login_vo import LoginVO
from base.com.vo.employee_vo import EmplVO
from base.com.dao.employee_dao import EmpDAO


@app.route("/")
def load_login():
    return render_template("admin/login.html")


@app.route("/validate_login", methods=['POST'])
def validate_login():

    username = request.form.get("username")
    password = request.form.get("password")

    login_vo = LoginVO()
    login_vo.login_username = username

    login_dao = LoginDAO()
    db_user = login_dao.get_login_by_username(login_vo)

    if db_user is None:
        return "Invalid Username"

    if not db_user.login_status:
        return "User Blocked"

    if db_user.login_password != password:
        return "Invalid Password"

    emp_dao = EmpDAO()
    emp = emp_dao.get_emp_by_login_id(db_user.login_id)

    if emp is None:
        return "Employee not found"

    session['login_id'] = db_user.login_id
    session['role'] = db_user.login_role
    session['emp_id'] = emp.emp_id
    session['full_name'] = emp.full_name

    print("ROLE:", db_user.login_role)

    if db_user.login_role == "admin":
        print("Redirecting to ADMIN")
        return redirect("/admin_dashboard")
    else:
        print("Redirecting to USER")
        return redirect("/user_dashboard")

    # if db_user.login_role == "admin":
    #     return redirect("/admin_dashboard")
    # else:
    #     return redirect("/user_dashboard")






@app.route('/logout')
def logout():

    # clear session completely
    session.clear()

    return redirect('/')