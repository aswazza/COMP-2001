# people.py

import os
import re
from functools import wraps

import requests
from flask import abort, make_response, request
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from sqlalchemy import or_

from config import db
from models import Person, Role, person_schema, people_schema


AUTHENTICATOR_URL = os.environ.get(
    "AUTHENTICATOR_URL",
    "https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users",
)
token_serializer = URLSafeTimedSerializer(
    os.environ.get("PROFILE_API_SECRET", "development-only-change-me"),
    salt="profile-service",
)


def _bearer_profile():
    header = request.headers.get("Authorization", "")
    if not header.startswith("Bearer "):
        abort(401, "Authentication required")

    token = header.split(" ", 1)[1].strip()
    if not token:
        abort(401, "Authentication required")
    try:
        username = token_serializer.loads(token, max_age=3600)
    except (BadSignature, SignatureExpired):
        abort(401, "Invalid or expired authentication token")

    profile = Person.query.filter_by(username=username).first()
    if profile is None:
        abort(401, "Unknown authenticated profile")
    return profile


def _is_admin(profile):
    return any(role.role_name == "administrator" for role in profile.roles)


def _require_owner_or_admin(username):
    actor = _bearer_profile()
    if not _is_admin(actor) and actor.username != username:
        abort(403, "You cannot access or modify this profile")
    return actor


def _clean_profile(body):
    allowed = {
        "email",
        "fname",
        "lname",
        "location",
        "preferred_activity",
        "saved_trails",
    }
    return {key: body[key].strip() if isinstance(body[key], str) else body[key]
            for key in allowed if key in body}


def login(body):
    body = body or {}
    email = str(body.get("email", "")).strip()
    password = str(body.get("password", "")).strip()
    if not email or not password:
        abort(400, "Email and password are required")

    try:
        response = requests.post(
            AUTHENTICATOR_URL,
            json={"email": email, "password": password},
            timeout=10,
        )
    except requests.RequestException:
        abort(502, "Authenticator is unavailable")

    if response.status_code != 200:
        abort(401, "Invalid username or password")

    payload = response.json()
    verified = isinstance(payload, list) and len(payload) == 2 and payload[1] is True
    if not verified:
        abort(401, "Invalid username or password")

    profile = Person.query.filter_by(email=email.lower()).first()
    if profile is None:
        abort(404, "Authenticated account has no Trail App profile")

    result = person_schema.dump(profile)
    result["access_token"] = token_serializer.dumps(profile.username)
    return result


def read_all():
    actor = _bearer_profile()
    if not _is_admin(actor):
        abort(403, "Administrator role required")
    return people_schema.dump(Person.query.order_by(Person.username).all())


def read_one(username):
    _require_owner_or_admin(username)
    profile = Person.query.filter_by(username=username).first()
    if profile is None:
        abort(404, f"Profile '{username}' not found")
    return person_schema.dump(profile)


def create(person):
    username = str(person.get("username", "")).strip()
    email = str(person.get("email", "")).strip().lower()
    if not re.fullmatch(r"[A-Za-z0-9_. -]{3,64}", username):
        abort(400, "Username must contain 3-64 letters, numbers, spaces, dots, underscores or hyphens")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        abort(400, "A valid email address is required")

    if Person.query.filter(or_(Person.username == username, Person.email == email)).first():
        abort(409, "Username or email already exists")

    values = _clean_profile(person)
    profile = Person(username=username, email=email, **values)
    profile.roles.append(Role.query.filter_by(role_name="member").first())
    db.session.add(profile)
    db.session.commit()
    return person_schema.dump(profile), 201


def update(username, person):
    _require_owner_or_admin(username)
    profile = Person.query.filter_by(username=username).first()
    if profile is None:
        abort(404, f"Profile '{username}' not found")

    values = _clean_profile(person)
    if "email" in values:
        existing = Person.query.filter(Person.email == values["email"].lower(), Person.person_id != profile.person_id).first()
        if existing:
            abort(409, "Email already exists")
        values["email"] = values["email"].lower()
    for key, value in values.items():
        setattr(profile, key, value)

    db.session.commit()
    return person_schema.dump(profile)


def delete(username):
    _require_owner_or_admin(username)
    profile = Person.query.filter_by(username=username).first()
    if profile is None:
        abort(404, f"Profile '{username}' not found")
    db.session.delete(profile)
    db.session.commit()
    return make_response("", 204)


def set_role(username, role):
    actor = _require_owner_or_admin(username)
    if not _is_admin(actor):
        abort(403, "Administrator role required")

    profile = Person.query.filter_by(username=username).first()
    if profile is None:
        abort(404, f"Profile '{username}' not found")

    role_name = str(role.get("role_name", "")).strip().lower()
    selected_role = Role.query.filter_by(role_name=role_name).first()
    if selected_role is None:
        abort(400, "Role must be member or administrator")
    profile.roles = [selected_role]
    db.session.commit()
    return person_schema.dump(profile)