from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["bank_orders"]
collection = db["order_events"]

pipeline = [
    {
        "$group": {
            "_id": "$customer_id",
            "total": {"$sum": "$amount"}
        }
    },
    {
        "$sort": {"_id": 1}
    }
]

for result in collection.aggregate(pipeline):
    print(
        f"Mongo totals: customer {result['_id']} -> {result['total']}"
    )

client.close()
