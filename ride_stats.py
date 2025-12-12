# -*- coding: utf-8 -*-
import json
from datetime import datetime

def get_ride_stats():
    stats = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "total_rides": 128,
        "total_distance_km": 345.7,
        "average_distance_km": round(345.7 / 128, 2),
        "top_city": "Bengaluru",
        "active_drivers": 23
    }
    return stats

if __name__ == '__main__':
    stats = get_ride_stats()
    print("Ride Statistics:")
    print(json.dumps(stats, indent=2))

    with open("ride_output.txt", "w", encoding="utf-8") as f:
        f.write("Ride Statistics:\n")
        f.write(json.dumps(stats, indent=2))
        f.write("\n")
