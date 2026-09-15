"""
GIS endpoints.
==============
Serve spatial data as GeoJSON using PostGIS functions.
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, text

from app.api.deps import get_current_user
from app.database import get_db
from app.models.location import Location
from app.models.user import User

router = APIRouter()


@router.get("/locations", response_model=dict)
def get_locations_geojson(
    location_type: str | None = Query(None, description="Filter by location type"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """Get all locations as a GeoJSON FeatureCollection using PostGIS ST_AsGeoJSON."""
    query = db.query(
        Location.id,
        Location.name,
        Location.type,
        Location.address,
        Location.is_active,
        func.ST_AsGeoJSON(Location.coordinates).label("geojson"),
    )

    if location_type:
        query = query.filter(Location.type == location_type)

    query = query.filter(Location.is_active == True)
    locations = query.all()

    features = []
    for loc in locations:
        # ST_AsGeoJSON returns a JSON string; parse it
        import json
        geometry = json.loads(loc.geojson) if loc.geojson else {"type": "Point", "coordinates": [0, 0]}

        features.append({
            "type": "Feature",
            "geometry": geometry,
            "properties": {
                "id": loc.id,
                "name": loc.name,
                "type": loc.type,
                "address": loc.address,
                "is_active": loc.is_active,
            }
        })

    return {
        "type": "FeatureCollection",
        "features": features
    }


@router.get("/nearby", response_model=dict)
def get_nearby_locations(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude"),
    radius_m: float = Query(5000, description="Search radius in metres"),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    """
    Find locations within a given radius using PostGIS ST_DWithin.
    Returns locations sorted by distance from the query point.
    """
    # Create a geography point from the query coordinates
    point_wkt = f"SRID=4326;POINT({lon} {lat})"

    query = db.query(
        Location.id,
        Location.name,
        Location.type,
        Location.address,
        func.ST_Distance(
            func.ST_GeogFromText(func.ST_AsText(Location.coordinates)),
            func.ST_GeogFromText(point_wkt),
        ).label("distance_m"),
    ).filter(
        func.ST_DWithin(
            func.ST_GeogFromText(func.ST_AsText(Location.coordinates)),
            func.ST_GeogFromText(point_wkt),
            radius_m,
        ),
        Location.is_active == True,
    ).order_by("distance_m")

    results = query.all()

    return {
        "query": {"lat": lat, "lon": lon, "radius_m": radius_m},
        "count": len(results),
        "locations": [
            {
                "id": r.id,
                "name": r.name,
                "type": r.type,
                "address": r.address,
                "distance_m": round(r.distance_m, 1) if r.distance_m else None,
            }
            for r in results
        ],
    }
