from datetime import timedelta

from flask import render_template
from flask import jsonify
from sqlalchemy import func, case
from base import app, db
from base.com.vo.drowsiness_vo import DrowsinessVO
from base.com.vo.emotion_vo import EmotionVO
from base.com.vo.employee_vo import EmplVO
from base.com.vo.camera_vo import CameraVO
from datetime import datetime, timedelta
from flask import jsonify
from sqlalchemy import func, case


@app.route("/view_ai_camera")
def view_ai_camera():
    data = db.session.query(
        EmotionVO.created_at,
        EmotionVO.emotion,
        EmotionVO.confidence,
        DrowsinessVO.status,
        DrowsinessVO.ear_value,
        EmplVO.full_name,
        CameraVO.camera_name
    ).join(
        DrowsinessVO,
        (EmotionVO.emp_id == DrowsinessVO.emp_id) &
        (EmotionVO.camera_id == DrowsinessVO.camera_id)
    ).join(
        EmplVO,
        EmotionVO.emp_id == EmplVO.emp_id
    ).join(
        CameraVO,
        EmotionVO.camera_id == CameraVO.camera_id
    ).order_by(
        EmotionVO.created_at.desc()
    ).all()
    # ✅ convert time
    new_data = []
    for row in data:
        ist_time = row[0] + timedelta(hours=5, minutes=30)
        new_row = list(row)
        new_row[0] = ist_time.strftime("%d-%m-%Y %I:%M:%S %p")
        new_data.append(new_row)

    return render_template("admin/view_ai_camera.html", data=new_data)
@app.route('/admin_dashboard')
def admin_dashboard():

    total_session = EmotionVO.query.count()
    active_monitoring_time = db.session.query(
        EmotionVO.emp_id
    ).distinct().count()

    total_emotions = EmotionVO.query.count()

    total_drowsy = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("drowsy")
    ).count()

    total_normal = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("normal")
    ).count()

    total_ai_detections = total_emotions + total_drowsy + total_normal

    total_alerts = total_drowsy


    return render_template("admin/index.html",total_session=total_session, active_monitoring_time=active_monitoring_time, total_emotions=total_emotions,
        total_drowsy=total_drowsy,
        total_normal=total_normal, total_ai_detections=total_ai_detections, total_alerts=total_alerts
    )

@app.route('/dashboard_data')
def dashboard_data():

    total_session = EmotionVO.query.count()

    active_monitoring_time = db.session.query(
        EmotionVO.emp_id
    ).distinct().count()

    total_emotions = EmotionVO.query.count()

    total_drowsy = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("drowsy")
    ).count()

    total_normal = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("normal")
    ).count()

    total_ai_detections = total_emotions + total_drowsy + total_normal

    total_alerts = total_drowsy

    return jsonify({
        "total_session": total_session,
        "active_monitoring_time": active_monitoring_time,
        "total_ai_detections": total_ai_detections,
        "total_alerts": total_alerts
    })

@app.route("/ai_chart_data")
def ai_chart_data():

    # total emotions
    total_emotions = db.session.query(EmotionVO).count()

    # drowsy count
    total_drowsy = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("drowsy")
    ).count()

    # normal count
    total_normal = db.session.query(DrowsinessVO).filter(
        DrowsinessVO.status.ilike("normal")
    ).count()

    return jsonify({
        "labels": ["Emotion", "Drowsy", "Normal"],
        "total": [total_emotions, total_drowsy, total_normal],
        "drowsy": [0, total_drowsy, 0],
        "normal": [0, 0, total_normal]
    })