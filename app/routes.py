
from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash
)
from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import User
from app.forms import RegistrationForm, LoginForm

main = Blueprint("main", __name__)


# Homepage
@main.route("/")
def home():
    return render_template("index.html")


# User registration
@main.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = RegistrationForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:
            flash("This email is already registered.", "danger")
            return render_template("register.html", form=form)

        user = User(
            name=form.name.data.strip(),
            email=email,
            role=form.role.data
        )

        user.set_password(form.password.data)

        try:
            db.session.add(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()
            flash("Unable to create account. Please try again.", "danger")
            return render_template("register.html", form=form)

        flash("Registration successful. Please log in.", "success")

        return redirect(url_for("main.login"))

    return render_template("register.html", form=form)


# User login
@main.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = LoginForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        user = User.query.filter_by(email=email).first()

        if user and user.is_active and user.check_password(
            form.password.data
        ):
            login_user(user)

            flash("Login successful.", "success")

            return redirect(url_for("main.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html", form=form)


# User dashboard
@main.route("/dashboard")
@login_required
def dashboard():

    return render_template(
        "dashboard.html",
        user=current_user
    )


# User logout
@main.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    flash("You have been logged out.", "success")

    return redirect(url_for("main.home"))
