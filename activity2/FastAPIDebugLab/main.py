from fastapi import FastAPI

app = FastAPI(title="Inventory Debugging API")

items = {
    1: {"name": "Laptop", "price": 50000, "stock": 5},
    2: {"name": "Mouse", "price": 1000, "stock": 10},
    3: {"name": "Keyboard", "price": 2000, "stock": 0},
}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    item = items.get(item_id)

    if item is None:
        return {"error": "Item not found"}

    if item["stock"] == 0:
        stock_value = 0
    else:
        stock_value = item["price"] / item["stock"]

    return {
        "item_id": item_id,
        "name": item["name"],
        "price": item["price"],
        "stock": item["stock"],
        "stock_value": stock_value
    }