from flask import render_template, redirect, url_for, flash
from . import auth
from .forms import RegisterForm, LoginForm
from app import db
from app.models import User


@auth.route("/register", methods=["GET", "POST"])
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        existing_user = User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_user:
            flash("Email already exists!")
            return redirect(url_for("auth.register"))

        user = User(
            username=form.username.data,
            email=form.email.data
        )

        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("Registration Successful!")

        return redirect(url_for("main.home"))

    return render_template("auth/register.html", form=form)
from flask_login import login_user, logout_user, login_required
@auth.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = User.query.filter_by(
            email=form.email.data
        ).first()

        if user and user.check_password(form.password.data):

            login_user(user)

            flash("Login Successful!")

            return redirect(url_for("main.home"))

        flash("Invalid Email or Password")

    return render_template("auth/login.html", form=form)
@auth.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.")

    return redirect(url_for("main.home"))