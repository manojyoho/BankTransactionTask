from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["bank_orders"]
collection = db["order_events"]

events = [
    {"customer_id": 1, "order_id": 101, "amount": 500},
    {"customer_id": 1, "order_id": 102, "amount": 300},
    {"customer_id": 1, "order_id": 103, "amount": 500},
    {"customer_id": 2, "order_id": 104, "amount": 700},
    {"customer_id": 2, "order_id": 105, "amount": 200}
]

collection.insert_many(events)

print("5 order events inserted successfully!")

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
    print(f"Mongo totals: customer {result['_id']} -> {result['total']}")

client.close()
