# from base import db
#
# class ProductVO(db.Model):
#
#     __tablename__ = "product_table"
#
#     product_id = db.Column("product_id",db.Integer, primary_key=True, autoincrement=True)
#     product_name = db.Column("product_name",db.String(255), nullable=False)
#     product_price = db.Column("product_price",db.Integer, nullable=False)
#     product_desc = db.Column("product_desc", db.String(255),nullable=False)
#     product_quantity = db.Column("product_quantity",db.Integer, nullable=False)
#
#     product_image_name = db.Column("product_image_name",db.String(255))
#     product_image_path = db.Column("product_image_path",db.String(255))
#
#     dept_id = db.Column("dept_id",db.Integer, db.ForeignKey('empdepartment.dept_id',ondelete="CASCADE",onupdate="CASCADE"),nullable=False)
#     emp_id = db.Column("emp_id",db.Integer, db.ForeignKey('emp_table.emp_id',ondelete="CASCADE",onupdate="CASCADE"),nullable=False)
#
#
#
#
#     def as_dict(self):
#         return {
#             "product_id": self.product_id,
#             "product_name": self.product_name,
#             "product_price": self.product_price,
#             "product_desc" : self.product_desc,
#             "product_quantity": self.product_quantity,
#             "product_image_name": self.product_image_name,
#             "product_image_path": self.product_image_path,
#             "dept_id": self.dept_id,
#             "emp_id": self.emp_id
#
#         }
#
#
# db.create_all()