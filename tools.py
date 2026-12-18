#Build a tool (plain Python, no AI)

ORDERS = {
    "1023": "Out for delivery, arriving in 10 minutes",
    "1024": "Being prepared at the restaurant",
    "1025": "Delivered",
}


def get_order_status(order_id):
    status = ORDERS.get(order_id)
    if status is None:
        return "Order not found."
    return f"Order {order_id}: {status}."


def cancel_order(order_id):
    status = ORDERS.get(order_id)
    if status is None:
        return "Order not found."
    if status != "Being prepared at the restaurant":
        return f"Order {order_id} cannot be cancelled. Current status: {status}."
    ORDERS[order_id] = "Cancelled"
    return f"Order {order_id} has been cancelled."


if __name__ == "__main__":
    print(cancel_order("1024"))
    print(cancel_order("1024"))
    print(cancel_order("1025"))
    print(cancel_order("9999"))
    print(get_order_status("1024"))
