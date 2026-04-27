from base import db
from base.com.vo.emotion_vo import EmotionVO


class EmotionDAO:

    # INSERT
    def insert_emotion(self, emotion_vo):
        db.session.add(emotion_vo)
        db.session.commit()

    # GET ALL
    def view_emotions(self):
        return EmotionVO.query.all()

    # GET BY EMPLOYEE
    def view_by_emp(self, emp_id):
        return EmotionVO.query.filter_by(emp_id=emp_id).all()

    # GET BY DEPARTMENT
    def view_by_dept(self, dept_id):
        return EmotionVO.query.filter_by(dept_id=dept_id).all()

    # GET HIGH CONFIDENCE ONLY
    def view_high_confidence(self, threshold=0.8):
        return EmotionVO.query.filter(EmotionVO.confidence >= threshold).all()