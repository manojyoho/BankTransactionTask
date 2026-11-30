from sqlalchemy import select

from database import SessionLocal
from models import Product, Order


def place_order(customer_id, product_id, qty, force_error=False):

    with SessionLocal() as session:

        with session.begin():

            # Find the product
            product = session.execute(
                select(Product)
                .where(Product.id == product_id)
                .with_for_update()
            ).scalar_one_or_none()

            if product is None:
                raise ValueError("Product not found")

            if qty <= 0:
                raise ValueError("Quantity must be greater than zero")

            # Check available stock
            if product.stock < qty:
                raise ValueError("Insufficient stock")

            old_stock = product.stock

            # Reduce stock
            product.stock -= qty

            # Test rollback
            if force_error:
                raise RuntimeError("Forced error for rollback testing")

            # Create order
            order = Order(
                customer_id=customer_id,
                product_id=product_id,
                quantity=qty
            )

            session.add(order)

        return old_stock, old_stock - qty