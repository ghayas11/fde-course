# Q1
from datetime import date

print(f"Report for {date.today()}")

import datetime

print(f"Report for {datetime.date.today()}")

# Q 02
from enum import StrEnum, auto


class paymentMethod(StrEnum):
    CASH = auto()
    CARD = auto()
    BANK_TRANSFER = auto()


for method in paymentMethod:
    print(method)
print(paymentMethod.CARD == "card")

# Q3
from enum import Enum


class OrderStatus(Enum):
    PENDING = "PENDING"
    DELIVERED = "DELIVERED"
    CANCELLED = "CANCELLED"


statuses = ["pending", "delivered", "fost", "Cancelled", "cancelled"]

for raw in statuses:
    try:
        status = OrderStatus(raw.strip().upper())
    except ValueError:
        print(f"Skipping '{raw}': not a valid status")
    else:
        print(status)

# Q4
from enum import Enum


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


tickets = [
    {"id": "T1", "priority": "high"},
    {"id": "T2", "priority": "low"},
    {"id": "T3", "priority": "urgent"},
    {"id": "T4", "priority": "critical"},
    {"id": "T5", "priority": "high"},
    {"id": "T6", "priority": "medium"},
]


counts = {priority: 0 for priority in TaskPriority}

for ticket in tickets:
    try:
        priority = TaskPriority(ticket["priority"])
    except ValueError:
        print(f"{ticket['id']}: unknown priority '{ticket['priority']}'")
        continue
    counts[priority] += 1

for priority, count in counts.items():
    print(f"{priority.value}: {count}")

# Q05
from datetime import date

tasks = [
    {"name": "Send invoices", "status": "done", "due": "2026-10-28"},
    {"name": "Update price list", "status": "in_progress", "due": "2026-10-30"},
    {"name": "Call Noor Foods", "status": "planned", "due": "2026-11-05"},
    {"name": "Fix delivery report", "status": "blocked", "due": "2026-10-31"},
]

today = date.today()

for task in tasks:
    due = date.fromisoformat(task["due"])
    if task["status"] != "done" and due < today:
        days = (today - due).days
        print(f"Overdue by {days} days: {task['name']} ({task['status']})")

# Mutable and immutable
# Q1
code = "ord-0042"
code_upper = code.upper()
updated = code.replace("-", "")
print(code)
print(code_upper)
print(updated)

# Q2
new_list = []
lists = [" amna ", "BILAL", " zara khan"]
for list in lists:
    new_list.append(list.strip().title())
print(new_list)

# 03
sku = "PEN-O42"
new_code = sku.replace("o", "0")
print(new_code)

# Collections and loops
# 01
Cities = ["Karachi", "Lahore", "Karachi", "Multan", "Lahore"]
unique_cities = set(Cities)
print(len(unique_cities))
print(sorted(unique_cities))

# Q02
seen = set()
order_ids = ["A101", "A102", "A101", "A103", "A102"]
for order in order_ids:
    if order in seen:
        print(f"Dublicate:{order}")
    else:
        seen.add(order)
print(seen)

# Q03
last_month = {"Noor Foods", "Bilal Traders", "Zara Textiles"}
this_month = {"Noor Foods", "Karachi Crafts"}

print(f"Those who stopped order{sorted(last_month - this_month)}")
print(f"Those who are new{sorted(this_month - last_month)}")
print(f"Those which stayed{sorted(last_month & this_month)}")

# Q1
text = "A102,Karachi Crafts,12800,pending"
order_id, customer, amount, status = text.split(",")
print(f"{customer} owes Rs {int(amount):,}")

# Q02
s = "rice, oil ,sugar "
print(" | ".join(part.strip() for part in s.split(",")))

# Q03
totals = [4500, 12800, 2300]

parts = [str(n) for n in totals]
total = sum(totals)

print(f"{' + '.join(parts)} = {total}")

# Q01
names = ["Noor", "Bilal", "Amna"]
result = names.sort()
print(result)
print(names)

# Q2
sales = [18500, 22300, 19800, 25400, 31200]
top_three = sorted(sales, reverse=True)[:3]
print(top_three)
print(sales)

# Q03
print(sorted(["noor", "Bilal", "amna"], key=str.lower))

# Q01
sum = 0
stock = {"pens": 120, "notebooks": 45, "staplers": 8}
for i in stock.values():
    sum += i
print(sum)

# 02
stock = {"pens": 120, "notebooks": 45, "staplers": 8}
for key, value in stock.items():
    if value <= 50:
        print(f"low Stock:{key} ({value})")

# Q3
orders = {
    "Noor Foods": [4500, 2300],
    "Bilal Traders": [7600],
    "Karachi Crafts": [12800, 3900],
}
for key, value in orders.items():
    print(f"{key}: {len(value)} order {sum(value)}")

# Q1
raw_tickets = [
    {"title": " refund not received ", "priority": "High", "open": 1},
    {"title": "late delivery", "priority": " urgent ", "open": 0},
    {"title": "WRONG ITEM SENT", "priority": "MEDIUM", "open": 1},
    {"title": "Late delivery ", "priority": "low", "open": 1},
]


def clean_tickets(raw_tickets):
    clan_tickets = []

    for value in raw_tickets:
        clan_tickets.append(
            {
                "title": value["title"].strip().title(),
                "priority": value["priority"].strip().lower(),
                "open": bool(value["open"]),
            }
        )
    return clan_tickets


clennn = clean_tickets(raw_tickets)
print(clennn)


#   Exception and Error Handling
# Q01
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None


to_int("123")

# Q02
inputs = ["12", "abc", "-3", "5", "2.5"]
for i in inputs:
    try:
        if i > "0":
            method = int(i)
        else:
            print(f"{i} is less than 0")
    except ValueError:
        print(f"{i} is not valid")

# Q03
import json
import logging

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)


def load_orders(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        log.warning("File not found: %s - returning an empty list", path)
        return []


if __name__ == "__main__":
    for p in ("orders.json", "missing.json"):
        orders = load_orders(p)
        print(f"{p}: {len(orders)} order(s) -> {orders}")


# Q01
def clean_emails(emails):
    cleaned = []
    for e in emails:
        if not isinstance(e, str) or not e.strip():
            return None
        cleaned.append(e.strip().lower())
    return cleaned


emails = [" AMNA@noorfoods.pk ", "   ", "bilal.traders"]
print(clean_emails(emails))
print(clean_emails([" AMNA@noorfoods.pk ", "bilal.traders"]))


# Q02
def validate_order(order):
    if not order.get("id"):
        raise ValueError("Order has no id")

    total = order.get("total")
    if isinstance(total, bool) or not isinstance(total, (int, float)):
        raise ValueError(f"Order {order['id']}: total must be a number, got {total!r}")
    if total <= 0:
        raise ValueError(f"Order {order['id']}: total must be more than 0, got {total}")

    status = order.get("status")
    if status not in ("pending", "delivered", "cancelled"):
        raise ValueError(f"Order {order['id']}: invalid status {status!r}")


orders = [
    {"id": "A101", "total": 4500, "status": "delivered"},
    {"id": "A102", "total": -200, "status": "pending"},
    {"total": 2300, "status": "delivered"},
    {"id": "A104", "total": "7600", "status": "delivered"},
    {"id": "A105", "total": 3900, "status": "lost"},
    {"id": "A106", "total": 6100, "status": "pending"},
]

for order in orders:
    try:
        validate_order(order)
    except ValueError as err:
        print(err)

# Q1
print("start")

try:
    total = int("abc")
    print("converted")
except ValueError as error:
    print(type(error))

print("done")

# Q02
import os


def load_orders(path="orders.json"):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return json.load(f)


def make_customer(name, phone=None):
    phone = (phone or "").strip() or None
    return {"name": name, "phone": phone}


def parse_total(text):
    try:
        return float(text)
    except ValueError as error:
        raise ValueError(f"Invoice total {text!r} is not a number") from error


def get_api_key():
    key = os.environ.get("API_KEY")
    if not key:
        raise RuntimeError("API_KEY environment variable is not set")
    return key


if __name__ == "__main__":
    get_api_key()
    orders = load_orders()
    print(f"Loaded {len(orders)} orders")


# Q3
def load_totals(lines):
    totals = []
    for line_number, line in enumerate(lines, start=1):
        _order_id, total_text = line.split(",")
        try:
            totals.append(int(total_text))
        except ValueError as error:
            raise ValueError(
                f"Line {line_number}: invalid total {total_text!r}"
            ) from error
    return totals


lines = ["A101,4500", "A102,abc", "A103,2300"]

try:
    print(load_totals(lines))
except ValueError as error:
    print(error)


# Classes and Object
# Q01
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passing(self):
        return self.score >= 50


# Q02
class Order:
    currency = "Rs"

    def __init__(self, customer, total):
        self.customer = customer
        self.total = total

    def label(self):
        return f"{self.customer}: {self.currency} {self.total}"


a = Order("Noor Foods", 4500)
b = Order("Bilal Traders", 12800)

print(a.label())
Order.currency = "PKR"
print(b.label())
print(a.label())


# Q03
class Order:
    def __init__(self, customer, total):
        self.customer = customer
        self.total = total
        self.paid = 0

    def remaining(self):
        return self.total - self.paid

    def is_paid(self):
        return self.remaining() == 0

    def pay(self, amount):
        if amount > self.remaining():
            raise ValueError(
                f"{self.customer} owes Rs {self.remaining()}, can't pay Rs {amount}"
            )
        self.paid += amount
