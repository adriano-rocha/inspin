from flask import render_template, url_for, redirect, abort
from inspin import app, database, bcrypt
from inspin.models import User, Photo
from flask_login import login_required, login_user, logout_user, current_user
from inspin.forms import FormLogin, FormCreateAccount, FormPhoto
import os
from werkzeug.utils import secure_filename

@app.route("/", methods=["GET", "POST"])
def home_page():
    form_login = FormLogin()
    if form_login.validate_on_submit():
        user = User.query.filter_by(email=form_login.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form_login.password.data):
            login_user(user)
            return redirect(url_for("profile", id_user=user.id))    
    return render_template("home_page.html", form=form_login)

@app.route("/create_account", methods=["GET", "POST"])
def create_account():
    form_create_account = FormCreateAccount()
    if form_create_account.validate_on_submit():
        password = bcrypt.generate_password_hash(form_create_account.password.data)
        user = User(username=form_create_account.username.data, email=form_create_account.email.data, password=password)
        database.session.add(user)
        database.session.commit()
        login_user(user, remember=True)
        return redirect(url_for("profile", id_user=user.id))
    return render_template("create_account.html", form=form_create_account)

@app.route("/profile/<id_user>", methods=["GET", "POST"])
@login_required
def profile(id_user):    
    if int(id_user) == int(current_user.id):
        form_photo = FormPhoto()
        if form_photo.validate_on_submit():
            file = form_photo.photo.data
            security_name = secure_filename(file.filename)
            file_path = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                                 app.config["UPLOAD_FOLDER"], security_name)    
            file.save(file_path)
            photo = Photo(image=security_name, user_id=current_user.id)
            database.session.add(photo)
            database.session.commit()
            return redirect(url_for("profile", id_user=current_user.id))  
        return render_template("profile.html", user=current_user, form=form_photo)
    else:
        user = database.session.get(User, int(id_user))
        return render_template("profile.html", user=user, form=None)
   
@app.route("/delete_photo/<int:photo_id>", methods=["POST"])
@login_required
def delete_photo(photo_id):
    photo = database.session.get(Photo, photo_id)
    if not photo:
        abort(404)

    if photo.user_id == current_user.id:
        # Deletar arquivo físico
        file_path = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                                 app.config["UPLOAD_FOLDER"], photo.image)
        if os.path.exists(file_path):
            os.remove(file_path)

        database.session.delete(photo)
        database.session.commit()

    return redirect(url_for('profile', id_user=current_user.id))

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("home_page"))

@app.route("/feed")
@login_required
def feed():
    photos = Photo.query.order_by(Photo.creation_date.desc()).all()
    return render_template("feed.html", photos=photos)