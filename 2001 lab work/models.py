# models.py

from datetime import datetime
import pytz

from config import db, ma

person_roles = db.Table(
    "PersonRole",
    db.Column(
        "person_id",
        db.Integer,
        db.ForeignKey("CW2.Profile.person_id", ondelete="CASCADE"),
        primary_key=True,
    ),
    db.Column(
        "role_id",
        db.Integer,
        db.ForeignKey("CW2.Role.role_id", ondelete="CASCADE"),
        primary_key=True,
    ),
    __table_args__={"schema": "CW2"},
)


class Role(db.Model):
    __tablename__ = "Role"
    __table_args__ = {"schema": "CW2"}

    role_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    role_name = db.Column(db.String(32), unique=True, nullable=False)


class Person(db.Model):
    __tablename__ = "Profile"
    __table_args__ = {"schema": "CW2"}

    person_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    fname = db.Column(db.String(32))
    lname = db.Column(db.String(32))
    location = db.Column(db.String(128))
    preferred_activity = db.Column(db.String(128))
    saved_trails = db.Column(db.String(4000))
    timestamp = db.Column(
        db.DateTime,
        default=lambda: datetime.now(pytz.timezone("Europe/London")),
        onupdate=lambda: datetime.now(pytz.timezone("Europe/London")),
        nullable=False,
    )
    roles = db.relationship(
        Role,
        secondary=person_roles,
        backref=db.backref("profiles", lazy="dynamic"),
    )


class PersonSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Person
        load_instance = True
        sqla_session = db.session
        include_relationships = True

    roles = ma.Nested(lambda: RoleSchema(many=True), dump_only=True)


class RoleSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Role
        load_instance = True
        sqla_session = db.session

    role_id = ma.Integer(dump_only=True)


person_schema = PersonSchema()
people_schema = PersonSchema(many=True)
role_schema = RoleSchema()