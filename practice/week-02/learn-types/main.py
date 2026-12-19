# Q01
def format_rupees(amount: int) -> str:
    return f"Rs {amount:,}"


def is_large(total: int, limit: int = 10000) -> bool:
    return total >= limit


def total_sales(sales: list[int]) -> int:
    return sum(sales)


# Q02
def find_order(orders: list[dict[str, str]], order_id: str) -> dict[str, str] | None:
    for order in orders:
        if order["id"] == order_id:
            return order
    return None


orders = [
    {"id": "A101", "status": "pending"},
    {"id": "A102", "status": "delivered"},
]

print(find_order(orders, "A102"))
print(find_order(orders, "Z999"))


# Q01
def average(totals: list[int]) -> float:
    return sum(totals) / len(totals)


def find_phone(phones: dict[str, str], customer: str) -> str | None:
    return phones.get(customer)


phones: dict[str, str] = {"Noor Foods": "0300-1234567"}
phone = find_phone(phones, "Noor Foods")
if phone is not None:
    print(phone.strip())

count: int = 5


# Q02
def clean_email(email: str) -> str:
    return email.strip().lower()


def apply_discount(price: float, percent: float) -> float:
    return price - price * percent / 100


s
