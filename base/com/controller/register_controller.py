from flask import render_template, request, redirect
from base import app

from base.com.dao.login_dao import LoginDAO
from base.com.dao.registrer_dao import RegDAO

from base.com.vo.login_vo import LoginVO
from base.com.vo.register_vo import RegVO


# 🔹 Load Register Page
@app.route('/register')
def load_register():
    return render_template('admin/register.html')


# 🔹 Insert Register Data
@app.route('/insert_register', methods=['POST'])
def insert_register():

    # -------- GET FORM DATA --------
    firstname = request.form.get("firstname")
    lastname = request.form.get("lastname")
    email = request.form.get("email")

    username = request.form.get("username")
    password = request.form.get("password")

    gender = request.form.get("gender")
    address = request.form.get("address")
    hobby = request.form.get("hobby")

    # -------- STEP 1: INSERT LOGIN --------
    login_vo = LoginVO()
    login_vo.login_username = username
    login_vo.login_password = password
    login_vo.login_role = "user"      # auto user
    login_vo.login_status = True

    login_dao = LoginDAO()
    login_dao.insert_login(login_vo)

    # -------- STEP 2: GET LOGIN ID --------
   # login_id = login_dao.find_login_id(login_vo)
    login_id = login_vo.login_id

    # -------- STEP 3: INSERT USER --------
    reg_vo = RegVO()
    reg_vo.user_firstname = firstname
    reg_vo.user_lastname = lastname
    reg_vo.user_email = email
    reg_vo.user_gender = gender
    reg_vo.user_address = address
    reg_vo.user_hobby = hobby
    reg_vo.user_login_id = login_id

    user_dao = RegDAO()
    user_dao.insert_user(reg_vo)

    # -------- REDIRECT TO LOGIN --------
    return redirect('/')