from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Base, Customer, Order

from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Manoj@10$",
    host="localhost",
    port=5432,
    database="bank_db"
)

engine = create_engine(
    connection_url,
    pool_size=5,
    max_overflow=2
)

# Create tables
Base.metadata.create_all(engine)

# Create session factory
SessionLocal = sessionmaker(bind=engine)


# Insert customers and orders
def insert_data():

    session = SessionLocal()

    try:
        # Delete old records
        session.query(Order).delete()
        session.query(Customer).delete()

        # Create customers
        c1 = Customer(
            name="Arun",
            email="arun@gmail.com",
            orders=[
                Order(product="Laptop", amount=50000),
                Order(product="Mouse", amount=1000)
            ]
        )

        c2 = Customer(
            name="Priya",
            email="priya@gmail.com",
            orders=[
                Order(product="Mobile", amount=20000),
                Order(product="Headphones", amount=2000)
            ]
        )

        c3 = Customer(
            name="Rahul",
            email="rahul@gmail.com",
            orders=[
                Order(product="Keyboard", amount=1500),
                Order(product="Monitor", amount=12000)
            ]
        )

        # Add customers
        session.add(c1)
        session.add(c2)
        session.add(c3)

        # Save data
        session.commit()

        print("Customers and orders inserted successfully")

    except Exception as e:
        session.rollback()
        print("Error:", e)

    finally:
        session.close()


# Get orders of one customer
def get_customer_orders(customer_id):

    session = SessionLocal()

    try:
        customer = session.get(Customer, customer_id)

        if customer is None:
            print("Customer not found")
            return

        print("\nOrders of", customer.name)

        for order in customer.orders:
            print(order.product, "-", order.amount)

    finally:
        session.close()


# Display customers with order counts
def show_customers():

    session = SessionLocal()

    try:
        customers = session.query(Customer).all()

        print("\nCustomers with order counts:")

        for customer in customers:
            print(customer.name, "-", len(customer.orders), "orders")

    finally:
        session.close()


# Execute program
insert_data()

get_customer_orders(1)

show_customers()

engine.dispose()
