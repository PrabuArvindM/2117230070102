from fastapi import APIRouter
from app.controllers.vehicle_controller import optimize_vehicles

router = APIRouter(
    prefix="/api"
)

router.get("/optimize")(optimize_vehicles)