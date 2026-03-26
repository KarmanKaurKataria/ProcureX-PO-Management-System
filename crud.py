def calculate_total(items):
    subtotal = sum(i.quantity * i.unit_price for i in items)
    tax = subtotal * 0.05
    return subtotal + tax