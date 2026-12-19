# Q01
from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    in_stock: bool = True


print(Product(name="Rice", price=1450))

for bad in [{"name": "Rice", "price": -50}, {"name": "", "price": 1450}]:
    try:
        Product(**bad)
    except ValidationError as e:
        for err in e.errors():
            print(err["loc"][0], "->", err["msg"])

# Q02
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Order(BaseModel):
    id: str
    customer: str
    total: int = Field(gt=0)
    status: Literal["pending", "delivered"] = "pending"


rows = [
    {"id": "A101", "customer": "Noor Foods", "total": 4500},
    {"id": "A102", "customer": "Bilal Traders", "total": -200},
    {"id": "A103", "total": 2300},
    {
        "id": "A104",
        "customer": "Karachi Crafts",
        "total": "7600",
        "status": "delivered",
    },
    {"id": "A105", "customer": "Zara Textiles", "total": 3900, "status": "lost"},
]

valid: list[Order] = []

for number, row in enumerate(rows, start=1):
    try:
        valid.append(Order(**row))
    except ValidationError as e:
        fields = ", ".join(str(err["loc"][0]) for err in e.errors())
        print(f"Row {number} rejected: {fields}")

print(f"{len(valid)} of {len(rows)} orders are valid")
# Q03
from pydantic import BaseModel, ValidationError


class Line(BaseModel):
    item: str
    quantity: int
    unit_price: int


class Invoice(BaseModel):
    customer: str
    lines: list[Line]

    def total(self) -> int:
        return sum(line.quantity * line.unit_price for line in self.lines)


data = {
    "customer": "Noor Foods",
    "lines": [
        {"item": "Rice", "quantity": 2, "unit_price": 1450},
        {"item": "Oil", "quantity": 1, "unit_price": 2100},
        {"item": "Sugar", "quantity": 3, "unit_price": 160},
    ],
}

invoice = Invoice(**data)
print(f"{invoice.customer}: Rs {invoice.total():,}")
