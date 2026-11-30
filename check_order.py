from database import SessionLocal
from models import Order, Product, Customer

with SessionLocal() as session:

    orders = session.query(Order).all()

    print("Successful Orders:")

    for order in orders:
        print(
            f"Order ID: {order.id}, "
            f"Customer ID: {order.customer_id}, "
            f"Product ID: {order.product_id}, "
            f"Quantity: {order.quantity}"
        )

    product = session.get(Product, 1)

    print("\nCurrent Product Stock:", product.stock)

