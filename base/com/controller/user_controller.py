import os
import signal
import subprocess
import psutil
from datetime import datetime
from flask import jsonify
from datetime import timedelta

from flask import render_template, session

from base import app, db
from base.com.dao.camera_dao import CameraDAO
from base.com.dao.employee_dao import EmpDAO

from base.com.vo.emotion_vo import EmotionVO
from base.com.vo.drowsiness_vo import DrowsinessVO
from base.com.vo.employee_vo import EmplVO
from base.com.vo.camera_vo import CameraVO


# =========================
# CAMERA PAGE
# =========================
@app.route('/camera')
def camera_page():
    return render_template("user/camera.html")


# =========================
# START CAMERA (FIXED)
# =========================
@app.route('/start_camera')
def start_camera():

    emp_id = session.get('emp_id')

    if not emp_id:
        return jsonify({"status": "error", "message": "Session expired"})

    emp_dao = EmpDAO()
    emp = emp_dao.get_emp_by_id(emp_id)

    if emp is None:
        return jsonify({"status": "error", "message": "Employee not found"})

    dept_id = emp.dept_id

    camera_dao = CameraDAO()

    camera = camera_dao.get_camera_by_emp_id(emp_id)

    if camera is None:

        camera_vo = CameraVO()
        camera_vo.emp_id = emp_id
        camera_vo.dept_id = dept_id
        camera_vo.camera_name = f"CAM_{emp_id}_{dept_id}"
        camera_vo.camera_code = f"C{emp_id}{dept_id}{datetime.now().strftime('%H%M%S')}"

        camera_dao.insert_camera(camera_vo)

        camera = camera_dao.get_camera_by_emp_id(emp_id)

    camera_id = camera.camera_id

    # =========================
    # FIX 1: CHECK REAL PROCESS
    # =========================
    pid = session.get('camera_pid')

    if pid:
        try:
            if psutil.pid_exists(pid):
                return jsonify({"status": "running", "message": "Camera already running"})
            else:
                # stale pid cleanup
                session.pop('camera_pid', None)
                session.pop('camera_running', None)
        except:
            session.pop('camera_pid', None)
            session.pop('camera_running', None)

    # =========================
    # START AI PROCESS
    # =========================
    process = subprocess.Popen([
        "python",
        "base/services/ai.py",
        str(emp_id),
        str(dept_id),
        str(camera_id)
    ])

    # =========================
    # STORE PROCESS INFO
    # =========================
    session['camera_pid'] = process.pid
    session['camera_running'] = True

    return jsonify({"status": "success", "message": "Camera Started"})


# =========================
# STOP CAMERA (FIXED)
# =========================
@app.route('/stop_camera')
def stop_camera():

    pid = session.get('camera_pid')

    if not pid:
        return jsonify({"status": "error", "message": "No camera running"})

    try:
        if psutil.pid_exists(pid):
            p = psutil.Process(pid)
            p.terminate()
            p.wait(timeout=5)

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

    # cleanup session
    session.pop('camera_pid', None)
    session.pop('camera_running', None)

    return jsonify({"status": "success", "message": "Camera Stopped"})


# =========================
# VIEW AI DATA
# =========================

# =========================
# USER DASHBOARD
# =========================
@app.route("/user_dashboard")
def user_dashboard():

    emp_id = session.get('emp_id')

    if not emp_id:
        return "Session expired"

    data = db.session.query(
        EmotionVO.created_at,
        EmotionVO.emotion,
        DrowsinessVO.status,
        CameraVO.camera_name,
        EmplVO.full_name
    ).outerjoin(
            DrowsinessVO,
            (EmotionVO.emp_id == DrowsinessVO.emp_id) &
            (EmotionVO.camera_id == DrowsinessVO.camera_id)
    ).join(
        CameraVO,
        EmotionVO.camera_id == CameraVO.camera_id
    ).join(
        EmplVO,
        EmotionVO.emp_id == EmplVO.emp_id
    ).filter(
        EmotionVO.emp_id == emp_id   # 👈 IMPORTANT (user-specific data)
    ).order_by(
        EmotionVO.created_at.desc()
    ).first()   # 👈 ONLY latest record

    full_name = session.get('full_name')

    print("Latest data:", data)

    return render_template("user/index.html", data=data, full_name=full_name)

@app.route("/get_latest_ai_data")
def get_latest_ai_data():

    emp_id = session.get('emp_id')

    if not emp_id:
        return jsonify({"error": "Session expired"})

    data = db.session.query(
        EmotionVO.created_at,
        EmotionVO.emotion,
        DrowsinessVO.status,
        CameraVO.camera_name,
        EmplVO.full_name
    ).outerjoin(
        DrowsinessVO,
        (EmotionVO.emp_id == DrowsinessVO.emp_id) &
        (EmotionVO.camera_id == DrowsinessVO.camera_id)
    ).join(
        CameraVO,
        EmotionVO.camera_id == CameraVO.camera_id
    ).join(
        EmplVO,
        EmotionVO.emp_id == EmplVO.emp_id
    ).filter(
        EmotionVO.emp_id == emp_id
    ).order_by(
        EmotionVO.created_at.desc()
    ).first()

    if data:
        utc_time = data[0]
        ist_time = utc_time + timedelta(hours=5, minutes=30)
        return jsonify({
            "emotion": data[1],
            "drowsiness": data[2],
            "camera": data[3],
            "employee": data[4],
            "time": ist_time.strftime("%d-%m-%Y %I:%M:%S %p")
        })
    else:
        return jsonify({"error": "No data"})

@app.route("/user_emotion_drowsy_stats")
def user_emotion_drowsy_stats():

    emp_id = session.get('emp_id')

    if not emp_id:
        return jsonify({"error": "Session expired"})

    data = db.session.query(
        EmotionVO.emotion,
        DrowsinessVO.status
    ).outerjoin(
        DrowsinessVO,
        (EmotionVO.emp_id == DrowsinessVO.emp_id) &
        (EmotionVO.camera_id == DrowsinessVO.camera_id)
    ).filter(
        EmotionVO.emp_id == emp_id
    ).all()

    emotion_count = {}
    drowsy_count = {}

    for row in data:
        emotion = row[0] or "Normal"
        status = row[1] or "Normal"

        if emotion:
            emotion_count[emotion] = emotion_count.get(emotion, 0) + 1

        if status:
            drowsy_count[status] = drowsy_count.get(status, 0) + 1

    return jsonify({
        "emotion": emotion_count,
        "drowsiness": drowsy_count
    })