from app.db import collection

def detect_anomalies(device_id, threshold=2.5):
    pipeline = [
        {"$match": {"device_id": device_id}},
        {
            "$setWindowFields": {
                "sortBy": {"ts": 1},
                "output": {
                    "rolling_avg": {
                        "$avg": "$value",
                        "window": {"documents": [-10, 0]}
                    },
                    "rolling_std": {
                        "$stdDevSamp": "$value",
                        "window": {"documents": [-10, 0]}
                    }
                }
            }
        },
        {
            "$addFields": {
                "z_score": {
                    "$divide": [
                        {"$subtract": ["$value", "$rolling_avg"]},
                        {"$add": ["$rolling_std", 0.001]}
                    ]
                }
            }
        },
        {"$match": {"z_score": {"$gt": threshold}}}
    ]

    return list(collection.aggregate(pipeline))