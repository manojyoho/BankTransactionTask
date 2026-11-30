
from pymongo import MongoClient

# 1. Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Test the connection
client.admin.command("ping")
print("MongoDB connected successfully!")

# 2. Create database and collections
db = client["hr_task2"]
employees = db["employees"]
departments = db["departments"]

# Clear old data so the program gives the same result each time
employees.delete_many({})
departments.delete_many({})

# 3. Insert one employee using insert_one()
employee_one = {
    "employee_id": 1,
    "name": "Arun",
    "department": "IT",
    "salary": 60000
}

result = employees.insert_one(employee_one)
print("Inserted employee ID:", result.inserted_id)

# 4. Insert four employees using insert_many()
employee_list = [
    {
        "employee_id": 2,
        "name": "Bala",
        "department": "HR",
        "salary": 45000
    },
    {
        "employee_id": 3,
        "name": "Charan",
        "department": "IT",
        "salary": 75000
    },
    {
        "employee_id": 4,
        "name": "Deepa",
        "department": "Sales",
        "salary": 50000
    },
    {
        "employee_id": 5,
        "name": "Ezhil",
        "department": "HR",
        "salary": 55000
    }
]

result = employees.insert_many(employee_list)

print("Inserted employee IDs:", result.inserted_ids)
print("Total employees:", employees.count_documents({}))

# 5. Find employees in the IT department
it_employees = employees.find({"department": "IT"})

print("\nEmployees in IT department:")

for emp in it_employees:
    print(emp)

# 6. Update Arun's salary using update_one()
result = employees.update_one(
    {"employee_id": 1},
    {"$set": {"salary": 65000}}
)

print("\nMatched documents:", result.matched_count)
print("Modified documents:", result.modified_count)

# Check the updated employee
updated_employee = employees.find_one({"employee_id": 1})
print("Updated employee:", updated_employee)

# 7. Find average salary per department using $match and $group
pipeline = [
    {
        "$match": {
            "salary": {"$gt": 0}
        }
    },
    {
        "$group": {
            "_id": "$department",
            "average_salary": {"$avg": "$salary"}
        }
    }
]

result = employees.aggregate(pipeline)

print("\nAverage salary per department:")

for department in result:
    print(department)

# 8. Insert department documents
department_data = [
    {"department": "IT", "manager": "Ramesh"},
    {"department": "HR", "manager": "Priya"},
    {"department": "Sales", "manager": "Kumar"}
]

departments.insert_many(department_data)
print("\nDepartments inserted successfully!")

# 9. Join employees with departments using $lookup
pipeline = [
    {
        "$lookup": {
            "from": "departments",
            "localField": "department",
            "foreignField": "department",
            "as": "department_details"
        }
    }
]

result = employees.aggregate(pipeline)

print("\nEmployees with department details:")

for employee in result:
    print(employee)

# 10. Close the connection
client.close()
