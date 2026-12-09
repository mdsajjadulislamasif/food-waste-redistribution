from flask_login import UserMixin
from datetime import datetime, timezone
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


def utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


# 1. Users table
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)

    __table_args__ = (
        db.CheckConstraint(
            "role IN ('business', 'collector', 'admin')"
        ),
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# 2. Food listings table
class FoodListing(db.Model):
    __tablename__ = "food_listings"

    id = db.Column(db.Integer, primary_key=True)
    business_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False
    )

    food_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    allergens = db.Column(db.Text, nullable=False)
    collection_location = db.Column(db.String(255), nullable=False)

    collection_start = db.Column(db.DateTime, nullable=False)
    collection_end = db.Column(db.DateTime, nullable=False)
    expiry_time = db.Column(db.DateTime, nullable=False)

    status = db.Column(
        db.String(20), default="available", nullable=False
    )
    created_at = db.Column(db.DateTime, default=utc_now)

    __table_args__ = (
        db.CheckConstraint("quantity > 0"),
        db.CheckConstraint("collection_start < collection_end"),
        db.CheckConstraint("collection_end <= expiry_time"),
        db.CheckConstraint(
            "status IN ('available', 'reserved', 'collected', 'expired', 'removed')"
        ),
    )

    business = db.relationship("User", backref="food_listings")


# 3. Reservations table
class Reservation(db.Model):
    __tablename__ = "reservations"

    id = db.Column(db.Integer, primary_key=True)

    listing_id = db.Column(
        db.Integer, db.ForeignKey("food_listings.id"), nullable=False
    )

    collector_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False
    )

    status = db.Column(
        db.String(20), default="active", nullable=False
    )

    reserved_at = db.Column(db.DateTime, default=utc_now)
    cancelled_at = db.Column(db.DateTime, nullable=True)
    collected_at = db.Column(db.DateTime, nullable=True)

    __table_args__ = (
        db.CheckConstraint(
            "status IN ('active', 'cancelled', 'completed', 'expired')"
        ),
        db.Index(
            "unique_active_reservation",
            "listing_id",
            unique=True,
            sqlite_where=db.text("status = 'active'")
        ),
    )

    listing = db.relationship("FoodListing", backref="reservations")
    collector = db.relationship("User", backref="reservations")


# 4. Notifications table
class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False
    )

    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)

    user = db.relationship("User", backref="notifications")
