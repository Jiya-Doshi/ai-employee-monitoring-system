# from base import app
# from flask import render_template, request, jsonify, redirect
# from base.com.dao.department_dao import DeptDAO
# from base.com.dao.employee_dao import EmpddDAO
# from base.com.dao.product_dao import ProductDAO
# from base.com.vo.product_vo import ProductVO
# import os
# from werkzeug.utils import secure_filename
#
#
# path = 'base/static/adminResources/product/'
# app.config['UPLOAD_FOLDER'] = path
#
#
# @app.route('/load_product')
# def load_product():
#
#     category_list = DeptDAO().read_dept()
#
#     return render_template('admin/addProduct.html', category_list=category_list)
#
# @app.route('/load_subcategory_ajax')
# def load_subcategory_ajax():
#
#     dept_id = request.args.get('dept_id')
#
#     if not dept_id:
#         return jsonify([])
#
#     subcategory_list = EmpddDAO().get_emp_by_dept_id(dept_id)
#
#     data = []
#     for i in subcategory_list:
#         data.append({
#             "emp_id": i.emp_id,
#             "emp_name": i.emp_name
#         })
#
#     return jsonify(data)
#
#
#
# @app.route('/insert_product', methods=['POST'])
# def insert_product():
#
#     product_vo = ProductVO()
#
#
#     product_vo.product_name = request.form.get('product_name')
#     product_vo.product_desc = request.form.get('product_desc')
#     product_vo.product_price = request.form.get('product_price')
#     product_vo.product_quantity = request.form.get('product_quantity')
#
#
#     product_vo.dept_id = request.form.get('dept_id')
#     product_vo.emp_id = request.form.get('emp_id')
#
#
#     file = request.files.get('product_image')
#
#     filename = secure_filename(file.filename)
#     file_path = app.config['UPLOAD_FOLDER']
#     file.save(os.path.join(file_path, filename))
#
#     product_vo.product_image_name = filename
#
#     imag_path = os.path.join(file_path, filename).replace("base", "..")
#     product_vo.product_image_path = imag_path
#
#     product_dao = ProductDAO()
#     product_dao.insert_product(product_vo)
#
#     return "File uploaded successfully"