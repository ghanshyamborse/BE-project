"""
Database seeding script.
========================
Initialises the database with roles, users, locations, and CCTV sources.
Uses the actual SQLAlchemy models and relationships.
"""

import sys
import os
import json

# Add backend directory to sys.path to import app modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.database import SessionLocal, engine, Base
from app.models.user import User, Role
from app.models.location import Location
from app.models.cctv_source import CCTVSource
from app.utils.security import hash_password
from app.utils.helpers import wkt_point


def seed_database():
    """Seed the database with initial structural data."""
    # Create all tables if they don't already exist
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        print("Starting database seeding...")

        # -------------------------------------------------------
        # 1. Seed Roles
        # -------------------------------------------------------
        role_names = ["administrator", "government", "citizen"]
        role_map = {}
        for rname in role_names:
            existing = db.query(Role).filter(Role.name == rname).first()
            if not existing:
                role = Role(name=rname, description=f"{rname.title()} role")
                db.add(role)
                db.flush()  # Get the ID immediately
                role_map[rname] = role
                print(f"  Created role: {rname}")
            else:
                role_map[rname] = existing

        # -------------------------------------------------------
        # 2. Seed Users
        # -------------------------------------------------------
        users_data = [
            {
                "username": "admin",
                "email": "admin@nashiksmartcity.gov.in",
                "password": "Admin123",
                "full_name": "System Administrator",
                "role": "administrator",
            },
            {
                "username": "gov_officer",
                "email": "officer@nashiksmartcity.gov.in",
                "password": "Officer123",
                "full_name": "Traffic Officer",
                "role": "government",
            },
            {
                "username": "citizen",
                "email": "citizen@example.com",
                "password": "Citizen123",
                "full_name": "Nashik Citizen",
                "role": "citizen",
            },
        ]

        for udata in users_data:
            existing = db.query(User).filter(User.username == udata["username"]).first()
            if not existing:
                user = User(
                    username=udata["username"],
                    email=udata["email"],
                    password_hash=hash_password(udata["password"]),
                    full_name=udata["full_name"],
                    role_id=role_map[udata["role"]].id,
                    is_active=True,
                )
                db.add(user)
                print(f"  Created user: {udata['username']} ({udata['role']})")

        db.commit()

        # -------------------------------------------------------
        # 3. Seed Locations from data/meta/locations.json
        # -------------------------------------------------------
        meta_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'meta', 'locations.json')
        if os.path.exists(meta_path):
            print("Seeding locations...")
            with open(meta_path, 'r') as f:
                locations_data = json.load(f)

            for loc_data in locations_data:
                existing = db.query(Location).filter(Location.name == loc_data['name']).first()
                if not existing:
                    new_loc = Location(
                        name=loc_data['name'],
                        type=loc_data['type'],
                        address=loc_data['address'],
                        city=loc_data['city'],
                        coordinates=wkt_point(loc_data['latitude'], loc_data['longitude']),
                        description=loc_data['description'],
                        is_permanent=True,
                        is_active=True,
                    )
                    db.add(new_loc)
                    print(f"  Created location: {loc_data['name']}")

            db.commit()
        else:
            print(f"  Warning: {meta_path} not found. Skipping location seeding.")

        # -------------------------------------------------------
        # 4. Seed CCTV Sources
        # -------------------------------------------------------
        print("Seeding CCTV sources...")
        locations = db.query(Location).all()
        for loc in locations:
            existing_cctv = db.query(CCTVSource).filter(CCTVSource.location_id == loc.id).first()
            if not existing_cctv:
                # Determine domain based on location type
                if loc.type in ("traffic_junction", "highway", "major_road", "flyover"):
                    domain = "traffic"
                    video_dir = "traffic"
                else:
                    domain = "crowd"
                    video_dir = "crowd"

                file_name = loc.name.lower().replace(" ", "_") + ".mp4"
                video_path = f"data/videos/{video_dir}/{file_name}"

                cctv = CCTVSource(
                    name=f"Cam - {loc.name}",
                    source_type="recorded",
                    video_path=video_path,
                    location_id=loc.id,
                    domain=domain,
                    description=f"Recorded video source for {loc.name}",
                    is_active=True,
                )
                db.add(cctv)
                print(f"  Created CCTV source: Cam - {loc.name} (domain={domain})")

        db.commit()

        print("\nDatabase seeding completed successfully.")
        print("Default credentials:")
        print("  Admin:      admin / Admin123")
        print("  Government: gov_officer / Officer123")
        print("  Citizen:    citizen / Citizen123")

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
