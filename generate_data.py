"""
Generate all sample e-commerce datasets for the Fabric Copilot Lab.
Run: python generate_data.py
Outputs CSV files to the data/ folder.
"""

import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# ---------- helpers ----------
FIRST_NAMES = [
    "James","Mary","Robert","Patricia","John","Jennifer","Michael","Linda","David","Elizabeth",
    "William","Barbara","Richard","Susan","Joseph","Jessica","Thomas","Sarah","Christopher","Karen",
    "Charles","Lisa","Daniel","Nancy","Matthew","Betty","Anthony","Margaret","Mark","Sandra",
    "Donald","Ashley","Steven","Dorothy","Paul","Kimberly","Andrew","Emily","Joshua","Donna",
    "Kenneth","Michelle","Kevin","Carol","Brian","Amanda","George","Melissa","Timothy","Deborah",
    "Ronald","Stephanie","Edward","Rebecca","Jason","Sharon","Jeffrey","Laura","Ryan","Cynthia",
    "Jacob","Kathleen","Gary","Amy","Nicholas","Angela","Eric","Shirley","Jonathan","Anna",
    "Stephen","Brenda","Larry","Pamela","Justin","Emma","Scott","Nicole","Brandon","Helen",
    "Benjamin","Samantha","Samuel","Katherine","Raymond","Christine","Gregory","Debra","Frank","Rachel",
    "Alexander","Carolyn","Patrick","Janet","Jack","Catherine","Dennis","Maria","Jerry","Heather",
    "Tyler","Diane","Aaron","Ruth","Jose","Julie","Adam","Olivia","Nathan","Joyce",
]
LAST_NAMES = [
    "Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis","Rodriguez","Martinez",
    "Hernandez","Lopez","Gonzalez","Wilson","Anderson","Thomas","Taylor","Moore","Jackson","Martin",
    "Lee","Perez","Thompson","White","Harris","Sanchez","Clark","Ramirez","Lewis","Robinson",
    "Walker","Young","Allen","King","Wright","Scott","Torres","Nguyen","Hill","Flores",
    "Green","Adams","Nelson","Baker","Hall","Rivera","Campbell","Mitchell","Carter","Roberts",
    "Turner","Phillips","Evans","Collins","Edwards","Stewart","Morris","Murphy","Cook","Rogers",
]
DOMAINS = ["gmail.com","outlook.com","yahoo.com","hotmail.com","protonmail.com"]
US_CITIES = [
    ("New York","NY"),("Los Angeles","CA"),("Chicago","IL"),("Houston","TX"),("Phoenix","AZ"),
    ("Philadelphia","PA"),("San Antonio","TX"),("San Diego","CA"),("Dallas","TX"),("San Jose","CA"),
    ("Austin","TX"),("Jacksonville","FL"),("Fort Worth","TX"),("Columbus","OH"),("Charlotte","NC"),
    ("Indianapolis","IN"),("San Francisco","CA"),("Seattle","WA"),("Denver","CO"),("Nashville","TN"),
    ("Portland","OR"),("Las Vegas","NV"),("Memphis","TN"),("Louisville","KY"),("Baltimore","MD"),
    ("Milwaukee","WI"),("Albuquerque","NM"),("Tucson","AZ"),("Fresno","CA"),("Mesa","AZ"),
    ("Atlanta","GA"),("Omaha","NE"),("Raleigh","NC"),("Miami","FL"),("Cleveland","OH"),
    ("Tampa","FL"),("Minneapolis","MN"),("Pittsburgh","PA"),("Cincinnati","OH"),("Orlando","FL"),
]
CA_CITIES = [("Toronto","ON"),("Vancouver","BC"),("Montreal","QC"),("Calgary","AB"),("Ottawa","ON"),("Edmonton","AB")]
UK_CITIES = [("London","ENG"),("Manchester","ENG"),("Birmingham","ENG"),("Edinburgh","SCT"),("Glasgow","SCT")]
SEGMENTS = ["Premium"]*15 + ["Standard"]*50 + ["Basic"]*35
CATEGORIES = {
    "Electronics": (["Laptop","Smartphone","Tablet","Headphones","Smart Watch","Camera","Monitor","Keyboard","Mouse","Speaker",
                      "Charger","USB Hub","Webcam","Router","External SSD","Drone","E-Reader","Microphone","Power Bank","TV"],
                    (50, 1200)),
    "Clothing": (["T-Shirt","Jeans","Jacket","Sneakers","Dress","Sweater","Shorts","Hoodie","Blazer","Skirt",
                   "Polo Shirt","Coat","Sandals","Boots","Scarf","Hat","Gloves","Belt","Socks Pack","Leggings"],
                 (10, 200)),
    "Home & Kitchen": (["Blender","Toaster","Coffee Maker","Vacuum","Air Fryer","Cookware Set","Knife Set","Cutting Board",
                         "Water Filter","Instant Pot","Rice Cooker","Food Processor","Dish Set","Towel Set","Bedding Set",
                         "Pillow","Lamp","Rug","Curtains","Storage Bins"],
                        (15, 300)),
    "Books": (["Fiction Novel","Non-Fiction","Cookbook","Self-Help","Biography","Science Book","History Book","Art Book",
                "Travel Guide","Children's Book","Comic Book","Poetry","Business Book","Tech Manual","Fantasy Novel",
                "Mystery Novel","Romance Novel","Thriller","Educational","Reference"],
               (5, 40)),
    "Sports & Outdoors": (["Yoga Mat","Dumbbells","Running Shoes","Bicycle","Tent","Sleeping Bag","Water Bottle","Backpack",
                            "Fitness Tracker","Resistance Bands","Jump Rope","Hiking Boots","Camping Stove","Fishing Rod",
                            "Basketball","Soccer Ball","Tennis Racket","Skateboard","Surfboard","Golf Clubs"],
                           (10, 500)),
}
PAYMENT_METHODS = ["Credit Card","Debit Card","PayPal","Apple Pay","Google Pay","Bank Transfer"]
ORDER_STATUSES = ["Completed"]*70 + ["Pending"]*15 + ["Cancelled"]*10 + ["Returned"]*5


def rand_date(start_str, end_str):
    s = datetime.strptime(start_str, "%Y-%m-%d")
    e = datetime.strptime(end_str, "%Y-%m-%d")
    return s + timedelta(days=random.randint(0, (e - s).days))


# ---------- 1) customers.csv ----------
print("Generating customers.csv ...")
customers = []
for i in range(500):
    cid = 1001 + i
    fn = random.choice(FIRST_NAMES)
    ln = random.choice(LAST_NAMES)
    r = random.random()
    if r < 0.80:
        city, state = random.choice(US_CITIES); country = "US"
    elif r < 0.92:
        city, state = random.choice(CA_CITIES); country = "CA"
    else:
        city, state = random.choice(UK_CITIES); country = "UK"
    email = f"{fn.lower()}.{ln.lower()}{cid}@{random.choice(DOMAINS)}"
    signup = rand_date("2023-01-01", "2025-12-31").strftime("%Y-%m-%d")
    seg = random.choice(SEGMENTS)
    customers.append((cid, fn, ln, email, city, state, country, signup, seg))

with open(os.path.join(DATA_DIR, "customers.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["customer_id","first_name","last_name","email","city","state","country","signup_date","customer_segment"])
    w.writerows(customers)

# ---------- 2) products.csv ----------
print("Generating products.csv ...")
products = []
pid = 2001
for cat, (items, (lo, hi)) in CATEGORIES.items():
    for item in items:
        price = round(random.uniform(lo, hi), 2)
        supplier = f"{random.choice(['Alpha','Beta','Gamma','Delta','Omega','Sigma','Zeta','Kappa'])} {random.choice(['Supply Co','Industries','Global','Direct','Wholesale'])}"
        subcat = f"{cat} - General"
        products.append((pid, item, cat, subcat, price, supplier))
        pid += 1

with open(os.path.join(DATA_DIR, "products.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["product_id","product_name","category","subcategory","unit_price","supplier"])
    w.writerows(products)

# ---------- 3) orders.csv & order_items.csv ----------
print("Generating orders.csv and order_items.csv ...")
orders = []
order_items = []
oid = 5001
oiid = 10001
product_ids = [p[0] for p in products]
customer_ids = [c[0] for c in customers]

for i in range(5000):
    cid = random.choice(customer_ids)
    odate = rand_date("2024-06-01", "2026-03-31")
    status = random.choice(ORDER_STATUSES)
    pm = random.choice(PAYMENT_METHODS)
    r = random.random()
    if r < 0.80:
        scity, sstate = random.choice(US_CITIES); scountry = "US"
    elif r < 0.92:
        scity, sstate = random.choice(CA_CITIES); scountry = "CA"
    else:
        scity, sstate = random.choice(UK_CITIES); scountry = "UK"

    num_items = random.choices([1,2,3,4,5], weights=[30,35,20,10,5])[0]
    total = 0.0
    items_for_order = random.sample(product_ids, min(num_items, len(product_ids)))
    for prod_id in items_for_order:
        prod = next(p for p in products if p[0] == prod_id)
        qty = random.randint(1, 5)
        up = prod[4]
        disc = random.choice([0, 0, 0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
        lt = round(qty * up * (1 - disc), 2)
        total += lt
        order_items.append((oiid, oid, prod_id, qty, up, disc, lt))
        oiid += 1

    orders.append((oid, cid, odate.strftime("%Y-%m-%d %H:%M:%S"), status, pm, scity, sstate, scountry, round(total, 2)))
    oid += 1

with open(os.path.join(DATA_DIR, "orders.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["order_id","customer_id","order_date","order_status","payment_method","shipping_city","shipping_state","shipping_country","total_amount"])
    w.writerows(orders)

with open(os.path.join(DATA_DIR, "order_items.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["order_item_id","order_id","product_id","quantity","unit_price","discount_pct","line_total"])
    w.writerows(order_items)

# ---------- 4) streaming_events.json ----------
print("Generating streaming_events.json ...")
import json

events = []
base_time = datetime(2026, 3, 31, 10, 0, 0)
for i in range(100):
    prod = random.choice(products)
    cust = random.choice(customers)
    evt_time = base_time + timedelta(seconds=random.randint(0, 3600))
    qty = random.randint(1, 3)
    total = round(qty * prod[4], 2)
    events.append({
        "event_id": f"evt-{10001+i}",
        "event_time": evt_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "order_id": 90001 + i,
        "customer_id": cust[0],
        "product_id": prod[0],
        "product_name": prod[1],
        "category": prod[2],
        "quantity": qty,
        "unit_price": prod[4],
        "total_amount": total,
        "payment_method": random.choice(PAYMENT_METHODS),
        "city": cust[4],
        "state": cust[5],
    })

with open(os.path.join(DATA_DIR, "streaming_events.json"), "w", encoding="utf-8") as f:
    json.dump(events, f, indent=2)

print(f"Done! Files created in {DATA_DIR}/")
print(f"  customers.csv    : {len(customers)} rows")
print(f"  products.csv     : {len(products)} rows")
print(f"  orders.csv       : {len(orders)} rows")
print(f"  order_items.csv  : {len(order_items)} rows")
print(f"  streaming_events.json : {len(events)} events")
