
from sqlalchemy import or_
from app import db
from app.models import FoodListing, Reservation, utc_now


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
