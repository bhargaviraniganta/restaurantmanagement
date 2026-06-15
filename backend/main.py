from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from database import supabase
from typing import List

app = FastAPI()

# -----------------------------
# Schemas
# -----------------------------
class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str
    role: str

class LoginRequest(BaseModel):
    email: str
    password: str

class OrderItem(BaseModel):
    menu_id: int
    qty: int

class OrderRequest(BaseModel):
    user_id: int
    items: List[OrderItem]

@app.get("/")
def read_root():
    return {"message": "Backend Running Successfully"}

@app.post("/register")
def register(user: RegisterRequest):
    response = (
        supabase.table("users")
        .insert({
            "name": user.name,
            "email": user.email,
            "password": user.password,
            "role": user.role
        })
        .execute()
    )
    return {"message": "User created"}

@app.post("/login")
def login(data: LoginRequest):
    response = (
        supabase.table("users")
        .select("*")
        .eq("email", data.email)
        .execute()
    )

    users = response.data

    if not users:
        raise HTTPException(status_code=401,detail="User not found")

    user = users[0]
    if user["password"] != data.password:
        raise HTTPException(status_code=401,detail="Wrong password")

    return {
        "access_token": "dummy_token",
        "role": user["role"],
        "name": user["name"],
        "user_id": user["id"]
    }

@app.post("/menu")
def add_menu_item(items: dict):
    response = (
        supabase.table("menu")
        .insert({
            "item_name": items["item_name"],
            "price": items["price"]
        })
        .execute()
    )

    return {
        "message": "Item added"
    }

@app.get("/menu")
def get_menu():
    response = (
        supabase.table("menu")
        .select("*")
        .execute()
    )

    return response.data

@app.delete("/menu/{item_id}")
def delete_item(item_id: int):

    response = (
        supabase.table("menu")
        .delete()
        .eq("id", item_id)
        .execute()
    )

    return {
        "message": "Deleted"
    }


@app.get("/users")
def get_users():
    response = (
        supabase.table("users")
        .select("*")
        .execute()
    )
    return response.data

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    response = (
        supabase.table("users")
        .delete()
        .eq("id", user_id)
        .execute()
    )
    return { "message": "Deleted"}


@app.post("/orders")
def create_order(order: OrderRequest):
    total = 0
    for item in order.items:
        menu_item = (
            supabase.table("menu")
            .select("*")
            .eq("id", item.menu_id)
            .execute()
        )

        price = float(menu_item.data[0]["price"])
        total += price * item.qty

    order_response = (
        supabase.table("orders")
        .insert({
            "user_id": order.user_id,
            "total": total
        })
        .execute()
    )

    order_id = order_response.data[0]["id"]

    for item in order.items:

        supabase.table("order_items").insert({
            "order_id": order_id,
            "menu_id": item.menu_id,
            "qty": item.qty
        }).execute()

    return {
        "message": "Order Created",
        "order_id": order_id,
        "total": total
    }

@app.get("/orders/{user_id}")
def get_orders(user_id: int):

    response = (
        supabase.table("orders")
        .select("*")
        .eq("user_id", user_id)
        .execute()
    )

    return response.data

@app.get("/order-items/{order_id}")
def get_order_items(order_id: int):

    response = (
        supabase.table("order_items")
        .select("qty, menu(*)")
        .eq("order_id", order_id)
        .execute()
    )

    return response.data

@app.get("/admindashboard")
def dashboard():

    orders = supabase.table("orders").select("*").execute()

    menu = supabase.table("menu").select("*").execute()

    total_orders = len(orders.data)

    revenue = sum(
        float(order["total"])
        for order in orders.data
    )

    menu_count = len(menu.data)

    recent_orders = orders.data[-5:]

    return {
        "total_orders": total_orders,
        "revenue": revenue,
        "menu_count": menu_count,
        "recent_orders": recent_orders
    }

@app.get("/all-orders")
def get_all_orders():

    response = (
        supabase.table("orders")
        .select("*")
        .order("id", desc=True)
        .execute()
    )

    return response.data

@app.put("/orders/{order_id}")
def update_order_status(order_id: int, status: str):
    response = (
        supabase.table("orders")
        .update({
            "status": status
        })
        .eq("id", order_id)
        .execute()
    )

    return {
        "message": "Status Updated"
    }