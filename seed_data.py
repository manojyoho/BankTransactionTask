from database import SessionLocal
from models import Customer, Product

with SessionLocal() as session:

    with session.begin():

        customer = Customer(
            name="Arun",
            email="arun@example.com",
            phone="9876543210"
        )

        product = Product(
            name="Laptop",
            price=500,
            stock=10
        )

        session.add(customer)
        session.add(product)

print("Test data inserted successfully!")