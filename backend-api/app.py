from flask import render_template
from config import app, db
from app.routes.AuthRoute import AuthRoute
from app.routes.LevelRoute import LevelRoute
from app.routes.UserRoute import UserRoute
from app.routes.ArticleRoute import ArticleRoute
from app.routes.CategoryRoute import CategoryRoute
from app.routes.CommentRoute import CommentRoute
from app.models.LevelModel import LevelModel
from app.models.UserModel import UserModel

app.register_blueprint(AuthRoute)
app.register_blueprint(LevelRoute)
app.register_blueprint(UserRoute)
app.register_blueprint(ArticleRoute)
app.register_blueprint(CategoryRoute)
app.register_blueprint(CommentRoute)

# def create_default_admin():
#     # Cek apakah level "Admin" sudah ada
#     admin_level = LevelModel.query.filter_by(name="Admin").first()
#     if not admin_level:
#         admin_level = LevelModel(name="Admin")
#         db.session.add(admin_level)
#         db.session.commit()
#         print("Level 'Admin' berhasil dibuat.")
    
#     # Cek apakah user admin sudah ada
#     admin_user = UserModel.query.filter_by(email="muhammadrahim.mr196@gmail.com").first()
#     if not admin_user:
#         admin_user = UserModel(
#             fullname="Muhammad Rahim",
#             email="muhammadrahim.mr196@gmail.com",
#             level_id=admin_level.id
#         )
#         admin_user.set_password("@Admin1234")  # Hash password
#         db.session.add(admin_user)
#         db.session.commit()
#         print("User admin berhasil dibuat.")
#     else:
#         print("User admin sudah ada.")

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # create_default_admin()
    app.run(
        host="0.0.0.0",
        port=app.config["PORT"],
        debug=app.config["DEBUG"],
    )