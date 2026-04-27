from base import app
from flask import render_template, request
from base.com.dao.emotion_dao import EmotionDAO
from base.com.dao.department_dao import DeptDAO
from base.com.dao.employee_dao import EmpDAO


def prepare_emotion_data(log_list):
    dept_dao = DeptDAO()
    emp_dao = EmpDAO()

    final_list = []

    for i in log_list:
        dept = dept_dao.get_by_id(i.dept_id)
        emp = emp_dao.get_by_id(i.emp_id)

        final_list.append({
            "dept_name": dept.dept_name if dept else "N/A",
            "emp_name": emp.emp_name if emp else "N/A",
            "emp_id": i.emp_id,
            "emotion": i.emotion,
            "time": i.timestamp
        })

    return final_list


@app.route('/view_emotion')
def view_emotion():
    dao = EmotionDAO()
    log_list = dao.get_all()

    final_list = prepare_emotion_data(log_list)

    return render_template("admin/viewEmotion.html",
                           log_list=final_list)