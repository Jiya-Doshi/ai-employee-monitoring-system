from flask import render_template,Flask
from base import app

@app.route('/')
def index():
    return render_template("admin/login.html")

@app.route('/index')
def home():
    return render_template("admin/index.html")

@app.route('/index_user')
def index_user():
    return render_template("user/index.html")

# @app.route('/register')
# def register():
#     return render_template("admin/register.html")