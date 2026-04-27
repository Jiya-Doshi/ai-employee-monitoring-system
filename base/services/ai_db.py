from base import db
from base.com.vo.drowsiness_vo import DrowsinessVO
from base.com.vo.emotion_vo import EmotionVO


# store last state in memory (FAST CHECK)
_last_emotion_cache = {}
_last_drowsiness_cache = {}


def save_emotion(emp_id, camera_id, dept_id, emotion):

    key = (emp_id, camera_id)

    # ✅ 1. FAST CHECK (prevents DB hit every frame)
    if key in _last_emotion_cache and _last_emotion_cache[key] == emotion:
        return

    # fallback DB check (safe for restart cases)
    last = EmotionVO.query.filter_by(
        emp_id=emp_id,
        camera_id=camera_id
    ).order_by(EmotionVO.created_at.desc()).first()

    if last and last.emotion == emotion:
        _last_emotion_cache[key] = emotion
        return

    obj = EmotionVO(
        emp_id=emp_id,
        camera_id=camera_id,
        dept_id=dept_id,
        emotion=emotion
    )

    db.session.add(obj)
    db.session.commit()

    _last_emotion_cache[key] = emotion


def save_drowsiness(emp_id, camera_id, dept_id, status, ear):

    key = (emp_id, camera_id)

    if key in _last_drowsiness_cache and _last_drowsiness_cache[key] == status:
        return

    last = DrowsinessVO.query.filter_by(
        emp_id=emp_id,
        camera_id=camera_id
    ).order_by(DrowsinessVO.created_at.desc()).first()

    if last and last.status == status:
        _last_drowsiness_cache[key] = status
        return

    obj = DrowsinessVO(
        emp_id=emp_id,
        camera_id=camera_id,
        dept_id=dept_id,
        status=status,
        ear_value = ear
    )

    db.session.add(obj)
    db.session.commit()

    _last_drowsiness_cache[key] = status