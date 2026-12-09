from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    abort
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from flask_wtf import FlaskForm
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from app import db
from app.models import User, FoodListing, Reservation, Notification
from app.forms import RegistrationForm, LoginForm, FoodListingForm
from app.decorators import role_required
from app.services import (
    expire_food_listings,
    create_notification,
    get_impact_statistics
)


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


# User logout
@main.route("/logout", methods=["POST"])
@login_required
def logout():

    if not FlaskForm().validate_on_submit():
        abort(400)

    logout_user()

    flash("You have been logged out successfully.", "success")

    return redirect(url_for("main.login"))


# User dashboard - PB20 impact statistics
@main.route("/dashboard")
@login_required
def dashboard():

    impact = get_impact_statistics()

    return render_template(
        "dashboard.html",
        user=current_user,
        impact=impact
    )


# Business access
@main.route("/business/dashboard")
@role_required("business")
def business_dashboard():
    return "Business Dashboard - Access Granted"


# Collector access
@main.route("/collector/dashboard")
@role_required("collector")
def collector_dashboard():
    return "Collector Dashboard - Access Granted"


# PB18 - Administration dashboard
@main.route("/admin/dashboard")
@login_required
@role_required("admin")
def admin_dashboard():

    stats = {
        "users": User.query.count(),
        "businesses": User.query.filter_by(role="business").count(),
        "collectors": User.query.filter_by(role="collector").count(),
        "listings": FoodListing.query.count(),
        "available": FoodListing.query.filter_by(status="available").count(),
        "reserved": FoodListing.query.filter_by(status="reserved").count(),
        "collected": FoodListing.query.filter_by(status="collected").count(),
        "reservations": Reservation.query.count()
    }

    users = User.query.order_by(User.created_at.desc()).all()

    listings = FoodListing.query.order_by(
        FoodListing.created_at.desc()
    ).all()

    return render_template(
        "admin_dashboard.html",
        stats=stats,
        users=users,
        listings=listings
    )


# Convert UK local time to UTC
def convert_to_utc(value):

    london = ZoneInfo("Europe/London")

    local_time = value.replace(tzinfo=london)
    utc_time = local_time.astimezone(timezone.utc)

    # Reject ambiguous or nonexistent clock-change times
    alternative = value.replace(tzinfo=london, fold=1)

    if local_time.utcoffset() != alternative.utcoffset():
        raise ValueError(
            "Please choose a time outside the clock-change period."
        )

    return utc_time.replace(tzinfo=None)


# Create a food listing
@main.route("/business/listings/create", methods=["GET", "POST"])
@role_required("business")
def create_listing():

    form = FoodListingForm()

    if form.validate_on_submit():

        try:
            start = convert_to_utc(form.collection_start.data)
            end = convert_to_utc(form.collection_end.data)
            expiry = convert_to_utc(form.expiry_time.data)

        except ValueError as error:
            flash(str(error), "danger")
            return render_template("create_listing.html", form=form)

        now = datetime.now(timezone.utc).replace(tzinfo=None)

        if start < now:
            flash("Collection start must be in the future.", "danger")

        elif end <= start:
            flash("Collection end must be after the start time.", "danger")

        elif expiry < end:
            flash("Food must not expire before collection ends.", "danger")

        else:

            listing = FoodListing(
                business_id=current_user.id,
                food_name=form.food_name.data.strip(),
                description=form.description.data.strip(),
                quantity=form.quantity.data,
                allergens=form.allergens.data.strip(),
                collection_location=form.collection_location.data.strip(),
                collection_start=start,
                collection_end=end,
                expiry_time=expiry,
                status="available"
            )

            try:
                db.session.add(listing)
                db.session.commit()

                flash("Food listing created successfully.", "success")

                return redirect(url_for("main.create_listing"))

            except SQLAlchemyError:
                db.session.rollback()
                flash("Unable to save the food listing.", "danger")

    return render_template("create_listing.html", form=form)


# View business food listings
@main.route("/business/listings")
@login_required
@role_required("business")
def my_listings():

    listings = FoodListing.query.filter_by(
        business_id=current_user.id
    ).order_by(FoodListing.created_at.desc()).all()

    return render_template(
        "my_listings.html",
        listings=listings
    )


# Edit business food listing
@main.route(
    "/business/listings/<int:listing_id>/edit",
    methods=["GET", "POST"]
)
@login_required
@role_required("business")
def edit_listing(listing_id):

    listing = FoodListing.query.filter_by(
        id=listing_id,
        business_id=current_user.id
    ).first_or_404()

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    if (
        listing.status != "available"
        or listing.expiry_time <= now
        or listing.collection_end <= now
    ):
        abort(403)

    form = FoodListingForm(obj=listing)

    if form.validate_on_submit():

        try:
            start = convert_to_utc(form.collection_start.data)
            end = convert_to_utc(form.collection_end.data)
            expiry = convert_to_utc(form.expiry_time.data)

        except ValueError as error:
            flash(str(error), "danger")
            return render_template("edit_listing.html", form=form)

        if start < now:
            flash("Collection start must be in the future.", "danger")

        elif end <= start:
            flash("Collection end must be after the start time.", "danger")

        elif expiry < end:
            flash("Food must not expire before collection ends.", "danger")

        else:

            try:
                updated = FoodListing.query.filter(
                    FoodListing.id == listing_id,
                    FoodListing.business_id == current_user.id,
                    FoodListing.status == "available",
                    FoodListing.expiry_time > now,
                    FoodListing.collection_end > now
                ).update({
                    "food_name": form.food_name.data.strip(),
                    "description": form.description.data.strip(),
                    "quantity": form.quantity.data,
                    "allergens": form.allergens.data.strip(),
                    "collection_location": form.collection_location.data.strip(),
                    "collection_start": start,
                    "collection_end": end,
                    "expiry_time": expiry
                })

                if updated != 1:
                    db.session.rollback()
                    abort(403)

                db.session.commit()

                flash("Food listing updated successfully.", "success")

                return redirect(url_for("main.my_listings"))

            except SQLAlchemyError:
                db.session.rollback()
                flash("Unable to update the food listing.", "danger")

    elif not form.is_submitted():

        london = ZoneInfo("Europe/London")

        for field in ["collection_start", "collection_end", "expiry_time"]:

            value = getattr(listing, field)

            getattr(form, field).data = value.replace(
                tzinfo=timezone.utc
            ).astimezone(london).replace(tzinfo=None)

    return render_template("edit_listing.html", form=form)


# Remove business food listing
@main.route(
    "/business/listings/<int:listing_id>/remove",
    methods=["POST"]
)
@login_required
@role_required("business")
def remove_listing(listing_id):

    if not FlaskForm().validate_on_submit():
        abort(400)

    listing = FoodListing.query.filter_by(
        id=listing_id,
        business_id=current_user.id
    ).first_or_404()

    try:
        updated = FoodListing.query.filter_by(
            id=listing.id,
            business_id=current_user.id,
            status="available"
        ).update({"status": "removed"})

        if updated != 1:
            db.session.rollback()
            flash("This listing cannot be removed.", "danger")

        else:
            db.session.commit()
            flash("Food listing removed successfully.", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to remove food listing.", "danger")

    return redirect(url_for("main.my_listings"))


# PB10 - Browse available food
@main.route("/collector/listings")
@login_required
@role_required("collector")
def browse_listings():

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    listings = FoodListing.query.filter(
        FoodListing.status == "available",
        FoodListing.expiry_time > now,
        FoodListing.collection_end > now
    ).order_by(FoodListing.expiry_time.asc()).all()

    return render_template(
        "browse_listings.html",
        listings=listings
    )


# PB11 - Reserve food
@main.route(
    "/collector/listings/<int:listing_id>/reserve",
    methods=["POST"]
)
@login_required
@role_required("collector")
def reserve_listing(listing_id):

    if not FlaskForm().validate_on_submit():
        abort(400)

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    try:
        updated = FoodListing.query.filter(
            FoodListing.id == listing_id,
            FoodListing.status == "available",
            FoodListing.expiry_time > now,
            FoodListing.collection_end > now
        ).update({"status": "reserved"})

        if updated != 1:
            db.session.rollback()
            flash("This food is no longer available.", "danger")

        else:
            reservation = Reservation(
                listing_id=listing_id,
                collector_id=current_user.id,
                status="active"
            )

            db.session.add(reservation)

            listing = db.session.get(FoodListing, listing_id)

            # PB19 - Notify business about reservation
            create_notification(
                listing.business_id,
                f"{current_user.name} has reserved your food listing: "
                f"{listing.food_name}."
            )

            db.session.commit()

            flash("Food reserved successfully.", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to reserve food.", "danger")

    return redirect(url_for("main.browse_listings"))


# View collector reservations
@main.route("/collector/reservations")
@login_required
@role_required("collector")
def my_reservations():

    reservations = Reservation.query.filter_by(
        collector_id=current_user.id
    ).order_by(Reservation.reserved_at.desc()).all()

    return render_template(
        "my_reservations.html",
        reservations=reservations
    )


# Cancel reservation
@main.route(
    "/collector/reservations/<int:reservation_id>/cancel",
    methods=["POST"]
)
@login_required
@role_required("collector")
def cancel_reservation(reservation_id):

    if not FlaskForm().validate_on_submit():
        abort(400)

    reservation = Reservation.query.filter_by(
        id=reservation_id,
        collector_id=current_user.id
    ).first_or_404()

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    listing_id = reservation.listing_id

    try:
        updated = Reservation.query.filter_by(
            id=reservation_id,
            collector_id=current_user.id,
            status="active"
        ).update({
            "status": "cancelled",
            "cancelled_at": now
        })

        if updated != 1:
            db.session.rollback()
            flash("Reservation cannot be cancelled.", "danger")

        else:
            listing = db.session.get(FoodListing, listing_id)

            if listing.status != "reserved":
                db.session.rollback()
                flash("Listing status has changed.", "danger")
                return redirect(url_for("main.my_reservations"))

            if (
                listing.expiry_time > now
                and listing.collection_end > now
            ):
                listing.status = "available"

            else:
                listing.status = "expired"

            # PB19 - Notify business about cancellation
            create_notification(
                listing.business_id,
                f"{current_user.name} has cancelled their reservation "
                f"for {listing.food_name}."
            )

            db.session.commit()

            flash("Reservation cancelled successfully.", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to cancel reservation.", "danger")

    return redirect(url_for("main.my_reservations"))


# PB12 - Confirm food collection
@main.route(
    "/business/listings/<int:listing_id>/collect",
    methods=["POST"]
)
@login_required
@role_required("business")
def confirm_collection(listing_id):

    if not FlaskForm().validate_on_submit():
        abort(400)

    listing = FoodListing.query.filter_by(
        id=listing_id,
        business_id=current_user.id
    ).first_or_404()

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    try:
        updated = FoodListing.query.filter(
            FoodListing.id == listing_id,
            FoodListing.business_id == current_user.id,
            FoodListing.status == "reserved",
            FoodListing.collection_start <= now,
            FoodListing.collection_end > now,
            FoodListing.expiry_time > now
        ).update({"status": "collected"})

        if updated != 1:
            db.session.rollback()
            flash(
                "Collection must be confirmed within the collection window.",
                "danger"
            )

        else:
            completed = Reservation.query.filter_by(
                listing_id=listing_id,
                status="active"
            ).update({
                "status": "completed",
                "collected_at": now
            })

            if completed != 1:
                db.session.rollback()
                flash("No active reservation found.", "danger")

            else:
                reservation = Reservation.query.filter_by(
                    listing_id=listing_id,
                    status="completed",
                    collected_at=now
                ).one()

                # PB19 - Notify collector about collection
                create_notification(
                    reservation.collector_id,
                    f"Your collection of {listing.food_name} "
                    f"has been confirmed successfully."
                )

                db.session.commit()

                flash(
                    "Food collection confirmed successfully.",
                    "success"
                )

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to confirm collection.", "danger")

    return redirect(url_for("main.my_listings"))


# Automatically expire unavailable food listings
@main.before_request
def check_food_expiry():

    expire_food_listings()


# PB19 - View notifications
@main.route("/notifications")
@login_required
def notifications():

    items = Notification.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Notification.created_at.desc()
    ).all()

    return render_template(
        "notifications.html",
        notifications=items,
        form=FlaskForm()
    )


# PB19 - Mark notification as read
@main.route(
    "/notifications/<int:notification_id>/read",
    methods=["POST"]
)
@login_required
def mark_notification_read(notification_id):

    if not FlaskForm().validate_on_submit():
        abort(400)

    notification = Notification.query.filter_by(
        id=notification_id,
        user_id=current_user.id
    ).first_or_404()

    try:
        notification.is_read = True
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Unable to update notification.", "danger")

    return redirect(url_for("main.notifications"))


# PB19 - Unread notification counter
@main.app_context_processor
def inject_notification_count():

    count = 0

    if current_user.is_authenticated:

        count = Notification.query.filter_by(
            user_id=current_user.id,
            is_read=False
        ).count()

    return {"unread_notification_count": count}