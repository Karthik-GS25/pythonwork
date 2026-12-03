# 24 partial gst

from functools import partial

def calculate_price(price, tax_rate):
    return price * (1 + tax_rate)

# Fix the tax rate so only the price must be supplied.
gst_18 = partial(calculate_price, tax_rate=0.18)
print("Laptop Price:", gst_18(100))
print("Mobile Price:", gst_18(200))
