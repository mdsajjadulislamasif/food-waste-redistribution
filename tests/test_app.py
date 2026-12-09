from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from app import db
from app.models import User, FoodListing, Reservation, Notification
from app.services import get_impact_statistics


# Helper: Log in a test user
def login(client, role):

    return client.post(
        "/login",
        data={
            "email": f"{role}@example.com",
            "password": "TestPassword123!"
        },
        follow_redirects=True
    )


# Helper: Create a test food listing
def create_test_listing(business_id):

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    listing = FoodListing(
        business_id=business_id,
        food_name="Test Bread",
        description="Surplus fresh bread",
        quantity=10,
        allergens="Gluten",
        collection_location="London",
        collection_start=now - timedelta(minutes=10),
        collection_end=now + timedelta(hours=2),
        expiry_time=now + timedelta(hours=3),
        status="available"
    )

    db.session.add(listing)
    db.session.commit()

    return listing


# T01 - Homepage
def test_homepage(client):

    response = client.get("/")

    assert response.status_code == 200


# T02 - User registration
def test_registration(client):

    response = client.post(
        "/register",
        data={
            "name": "New Business",
            "email": "newbusiness@example.com",
            "role": "business",
            "password": "Password123!",
            "confirm_password": "Password123!"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    user = User.query.filter_by(
        email="newbusiness@example.com"
    ).first()

    assert user is not None
    assert user.role == "business"
    assert user.check_password("Password123!")


# T03 - Valid login
def test_login(client, test_users):

    response = login(client, "business")

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert session.get("_user_id") == str(
            test_users["business"]
        )


# T04 - Invalid login
def test_invalid_login(client, test_users):

    response = client.post(
        "/login",
        data={
            "email": "business@example.com",
            "password": "WrongPassword"
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert "_user_id" not in session


# T05 - Protected dashboard
def test_dashboard_requires_login(client):

    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/login" in response.location


# T06 - Role-based access
def test_role_based_access(client, test_users):

    login(client, "collector")

    response = client.get("/business/listings/create")

    assert response.status_code == 403


# T07 - Food listing creation
def test_create_food_listing(client, test_users):

    login(client, "business")

    now = datetime.now(ZoneInfo("Europe/London"))

    response = client.post(
        "/business/listings/create",
        data={
            "food_name": "Fresh Sandwiches",
            "description": "Surplus sandwiches",
            "quantity": 20,
            "allergens": "Gluten",
            "collection_location": "London",
            "collection_start": (
                now + timedelta(hours=1)
            ).strftime("%Y-%m-%dT%H:%M"),
            "collection_end": (
                now + timedelta(hours=2)
            ).strftime("%Y-%m-%dT%H:%M"),
            "expiry_time": (
                now + timedelta(hours=3)
            ).strftime("%Y-%m-%dT%H:%M")
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    listing = FoodListing.query.filter_by(
        food_name="Fresh Sandwiches"
    ).first()

    assert listing is not None
    assert listing.quantity == 20
    assert listing.status == "available"
    assert listing.business_id == test_users["business"]


# T08 - Food reservation
def test_reservation(client, test_users):

    listing = create_test_listing(
        test_users["business"]
    )

    login(client, "collector")

    response = client.post(
        f"/collector/listings/{listing.id}/reserve",
        follow_redirects=True
    )

    assert response.status_code == 200

    db.session.refresh(listing)

    assert listing.status == "reserved"

    reservation = Reservation.query.filter_by(
        listing_id=listing.id,
        collector_id=test_users["collector"]
    ).first()

    assert reservation is not None
    assert reservation.status == "active"


# T09 - Reservation cancellation
def test_cancel_reservation(client, test_users):

    listing = create_test_listing(
        test_users["business"]
    )

    login(client, "collector")

    client.post(
        f"/collector/listings/{listing.id}/reserve"
    )

    reservation = Reservation.query.filter_by(
        listing_id=listing.id,
        status="active"
    ).one()

    response = client.post(
        f"/collector/reservations/{reservation.id}/cancel",
        follow_redirects=True
    )

    assert response.status_code == 200

    db.session.refresh(reservation)
    db.session.refresh(listing)

    assert reservation.status == "cancelled"
    assert listing.status == "available"


# T10 - Collection confirmation
def test_confirm_collection(client, test_users):

    listing = create_test_listing(
        test_users["business"]
    )

    listing.status = "reserved"

    reservation = Reservation(
        listing_id=listing.id,
        collector_id=test_users["collector"],
        status="active"
    )

    db.session.add(reservation)
    db.session.commit()

    login(client, "business")

    response = client.post(
        f"/business/listings/{listing.id}/collect",
        follow_redirects=True
    )

    assert response.status_code == 200

    db.session.refresh(listing)
    db.session.refresh(reservation)

    assert listing.status == "collected"
    assert reservation.status == "completed"


# T11 - PB19 notification creation
def test_notification_creation(client, test_users):

    listing = create_test_listing(
        test_users["business"]
    )

    login(client, "collector")

    client.post(
        f"/collector/listings/{listing.id}/reserve"
    )

    notification = Notification.query.filter_by(
        user_id=test_users["business"]
    ).first()

    assert notification is not None
    assert notification.is_read is False
    assert "Test Bread" in notification.message


# T12 - Mark notification as read
def test_mark_notification_read(client, test_users):

    notification = Notification(
        user_id=test_users["business"],
        message="Test notification",
        is_read=False
    )

    db.session.add(notification)
    db.session.commit()

    login(client, "business")

    response = client.post(
        f"/notifications/{notification.id}/read",
        follow_redirects=True
    )

    assert response.status_code == 200

    db.session.refresh(notification)

    assert notification.is_read is True


# T13 - Notification privacy
def test_notification_privacy(client, test_users):

    notification = Notification(
        user_id=test_users["business"],
        message="Private business notification",
        is_read=False
    )

    db.session.add(notification)
    db.session.commit()

    login(client, "collector")

    response = client.post(
        f"/notifications/{notification.id}/read"
    )

    assert response.status_code == 404

    db.session.refresh(notification)

    assert notification.is_read is False


# T14 - PB20 impact statistics
def test_impact_statistics(app, test_users):

    listing = create_test_listing(
        test_users["business"]
    )

    listing.status = "collected"

    db.session.commit()

    stats = get_impact_statistics()

    assert stats["total_listings"] == 1
    assert stats["collected_listings"] == 1
    assert stats["rescued_quantity"] == 10
    assert stats["available_listings"] == 0
    assert stats["rescue_rate"] == 100.0


# T15 - Administrator dashboard
def test_admin_dashboard(client, test_users):

    login(client, "admin")

    response = client.get("/admin/dashboard")

    assert response.status_code == 200


# T16 - Unauthorized administrator access
def test_admin_access_denied(client, test_users):

    login(client, "collector")

    response = client.get("/admin/dashboard")

    assert response.status_code == 403


# T17 - Logout
def test_logout(client, test_users):

    login(client, "business")

    response = client.post(
        "/logout",
        follow_redirects=True
    )

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert "_user_id" not in session