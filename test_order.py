from orders_service import place_order

try:
    old_stock, new_stock = place_order(
        customer_id=1,
        product_id=1,
        qty=2
    )

    print(f"Order placed: stock {old_stock} -> {new_stock}")

except Exception as e:
    print("Error:", e)