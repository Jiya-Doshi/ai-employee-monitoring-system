from base import db
from base.com.vo.login_vo import LoginVO


class LoginDAO:

    # ✅ Insert (Register)
    def insert_login(self, login_vo):
        db.session.add(login_vo)
        db.session.commit()

    # ✅ Get by username (for login check)
    def get_login_by_username(self, login_vo):
        return LoginVO.query.filter_by(
            login_username=login_vo.login_username
        ).first()

    # ✅ Update (for future use)
    def update_login(self, login_vo):
        db.session.merge(login_vo)
        db.session.commit()

    # ✅ Get by ID (useful later)
    def get_login_by_id(self, login_id):
        return LoginVO.query.get(login_id)