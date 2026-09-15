"""
API v1 Router.
===============
Aggregates all v1 endpoint routers into a single router.
"""

from fastapi import APIRouter

from app.api.v1 import (
    auth,
    users,
    locations,
    cctv_sources,
    traffic,
    crowd,
    weather,
    predictions,
    events,
    alerts,
    routes,
    reports,
    dashboard,
    gis,
    processing,
)

api_v1_router = APIRouter()

api_v1_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_v1_router.include_router(users.router, prefix="/users", tags=["Users"])
api_v1_router.include_router(locations.router, prefix="/locations", tags=["Locations"])
api_v1_router.include_router(cctv_sources.router, prefix="/cctv-sources", tags=["CCTV Sources"])
api_v1_router.include_router(traffic.router, prefix="/traffic", tags=["Traffic (ITME)"])
api_v1_router.include_router(crowd.router, prefix="/crowd", tags=["Crowd (IPSME)"])
api_v1_router.include_router(weather.router, prefix="/weather", tags=["Weather"])
api_v1_router.include_router(predictions.router, prefix="/predictions", tags=["Predictions"])
api_v1_router.include_router(events.router, prefix="/events", tags=["Events"])
api_v1_router.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
api_v1_router.include_router(routes.router, prefix="/routes", tags=["Routes"])
api_v1_router.include_router(reports.router, prefix="/reports", tags=["Reports"])
api_v1_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_v1_router.include_router(gis.router, prefix="/gis", tags=["GIS"])
api_v1_router.include_router(processing.router, prefix="/processing", tags=["AI Processing"])

