
from sqlalchemy import or_
from app import db
from app.models import FoodListing, Reservation, Notification, utc_now


def expire_food_listings():
    now = utc_now()

    try:
        expired_listings = FoodListing.query.filter(
            FoodListing.status.in_(["available", "reserved"]),
            or_(
                FoodListing.expiry_time <= now,
                FoodListing.collection_end <= now
            )
        )

        expired_count = expired_listings.update(
            {"status": "expired"},
            synchronize_session=False
        )

        expired_ids = db.session.query(FoodListing.id).filter(
            FoodListing.status == "expired"
        )

        Reservation.query.filter(
            Reservation.listing_id.in_(expired_ids),
            Reservation.status == "active"
        ).update(
            {"status": "expired"},
            synchronize_session=False
        )

        db.session.commit()

        return expired_count

    except Exception:
        db.session.rollback()
        raise


# PB19 - Create a notification
def create_notification(user_id, message):
    notification = Notification(
        user_id=user_id,
        message=message,
        is_read=False
    )

    db.session.add(notification)
    return notification

    # PB20 - Food waste impact statistics
def get_impact_statistics():

    total_listings = FoodListing.query.count()

    collected_listings = FoodListing.query.filter_by(
        status="collected"
    ).count()

    expired_listings = FoodListing.query.filter_by(
        status="expired"
    ).count()

    available_listings = FoodListing.query.filter_by(
        status="available"
    ).count()

    reserved_listings = FoodListing.query.filter_by(
        status="reserved"
    ).count()

    removed_listings = FoodListing.query.filter_by(
        status="removed"
    ).count()

    rescued_quantity = db.session.query(
        db.func.sum(FoodListing.quantity)
    ).filter(
        FoodListing.status == "collected"
    ).scalar() or 0

    eligible_listings = total_listings - removed_listings

    rescue_rate = (
        round(
            collected_listings / eligible_listings * 100,
            1
        )
        if eligible_listings > 0
        else 0.0
    )

    return {
        "total_listings": total_listings,
        "collected_listings": collected_listings,
        "expired_listings": expired_listings,
        "available_listings": available_listings,
        "reserved_listings": reserved_listings,
        "removed_listings": removed_listings,
        "rescued_quantity": rescued_quantity,
        "rescue_rate": rescue_rate
    }