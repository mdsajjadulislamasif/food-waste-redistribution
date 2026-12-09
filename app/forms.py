
from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SelectField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo
)


class RegistrationForm(FlaskForm):

    name = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=2, max=100)]
    )

    email = StringField(
        "Email Address",
        validators=[DataRequired(), Email(), Length(max=150)]
    )

    role = SelectField(
        "Account Type",
        choices=[
            ("business", "Business"),
            ("collector", "Collector")
        ],
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=8, max=128)]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password")]
    )

    submit = SubmitField("Create Account")


class LoginForm(FlaskForm):

    email = StringField(
        "Email Address",
        validators=[DataRequired(), Email(), Length(max=150)]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(max=128)]
    )

    submit = SubmitField("Login")
