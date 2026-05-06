import requests
from app.config.auth import headers
from app.algorithms.knapsack import knapsack
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


def get_optimized_result():

    depots_url = f"{BASE_URL}/evaluation-service/depots"
    vehicles_url = f"{BASE_URL}/evaluation-service/vehicles"

    depots_response = requests.get(depots_url, headers=headers)
    vehicles_response = requests.get(vehicles_url, headers=headers)

    depots_data = depots_response.json()
    vehicles_data = vehicles_response.json()

    depots = depots_data.get("depots", [])
    vehicles = vehicles_data.get("vehicles", [])

    final_result = []

    for depot in depots:

        depot_id = depot["ID"]
        max_hours = depot["MechanicHours"]

        result = knapsack(vehicles, max_hours)

        final_result.append({
            "DepotID": depot_id,
            "MechanicHours": max_hours,
            "BestImpact": result["BestImpact"],
            "SelectedTasks": result["SelectedTasks"]
        })

    return {
        "success": True,
        "totalDepots": len(final_result),
        "data": final_result
    }