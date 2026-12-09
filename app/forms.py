
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField
from wtforms import DateTimeLocalField, SubmitField
from wtforms.validators import DataRequired, Length
from wtforms.validators import NumberRange, InputRequired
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


class FoodListingForm(FlaskForm):

    food_name = StringField(
        "Food Name",
        validators=[DataRequired(), Length(max=100)]
    )

    description = TextAreaField(
        "Food Description",
        validators=[DataRequired(), Length(max=2000)]
    )

    quantity = IntegerField(
        "Quantity (Food Items)",
        validators=[InputRequired(), NumberRange(min=1)]
    )

    allergens = TextAreaField(
        "Allergen Information",
        validators=[DataRequired(), Length(max=1000)]
    )

    collection_location = StringField(
        "Collection Location",
        validators=[DataRequired(), Length(max=255)]
    )

    collection_start = DateTimeLocalField(
        "Collection Start",
        format="%Y-%m-%dT%H:%M",
        validators=[DataRequired()]
    )

    collection_end = DateTimeLocalField(
        "Collection End",
        format="%Y-%m-%dT%H:%M",
        validators=[DataRequired()]
    )

    expiry_time = DateTimeLocalField(
        "Food Expiry Time",
        format="%Y-%m-%dT%H:%M",
        validators=[DataRequired()]
    )

    submit = SubmitField("Save Food Listing")
