from base import db
from base.com.vo.register_vo import RegVO

class RegDAO:

    # 🔹 Insert user (registration)
    def insert_user(self, reg_vo):
        db.session.add(reg_vo)
        db.session.commit()

    # # 🔹 View all users (for admin side if needed)
    # def view_user(self):
    #     user_list = RegVO.query.all()
    #     return user_list

    # 🔹 Get user by login_id (important for dashboard / session)
    def get_user_by_login_id(self, login_id):
        user = RegVO.query.filter_by(user_login_id=login_id).first()
        return user

    # # 🔹 Delete user (optional - admin)
    # def delete_user(self, user_id):
    #     user = UserVO.query.get(user_id)
    #     db.session.delete(user)
    #     db.session.commit()
    #
    # # 🔹 Get single user by ID (optional - edit profile later)
    # def get_user_by_id(self, user_id):
    #     user = UserVO.query.get(user_id)
    #     return user
    #
    # # 🔹 Update user (optional - profile update later)
    # def update_user(self, user_vo):
    #     db.session.merge(user_vo)
    #     db.session.commit()