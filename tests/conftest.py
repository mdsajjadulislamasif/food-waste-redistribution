import pytest

from app import create_app, db
from app.models import User


@pytest.fixture
def app():

    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "foodshare-test-secret-key",
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "WTF_CSRF_ENABLED": False
    })

    with app.app_context():

        assert db.engine.url.database == ":memory:"

        db.create_all()

        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):

    return app.test_client()


@pytest.fixture
def test_users(app):

    business = User(
        name="Test Business",
        email="business@example.com",
        role="business"
    )

    collector = User(
        name="Test Collector",
        email="collector@example.com",
        role="collector"
    )

    admin = User(
        name="Test Admin",
        email="admin@example.com",
        role="admin"
    )

    for user in [business, collector, admin]:
        user.set_password("TestPassword123!")

    db.session.add_all([
        business,
        collector,
        admin
    ])

    db.session.commit()

    return {
        "business": business.id,
        "collector": collector.id,
        "admin": admin.id
    }