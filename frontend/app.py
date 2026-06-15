import streamlit as st
import requests
import pandas as pd

BASE_URL = "https://restaurantmanagement-vi41.onrender.com"

st.set_page_config(
    page_title="Restaurant Management System",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "token" not in st.session_state:
    st.session_state.token = None

if "role" not in st.session_state:
    st.session_state.role = None

if "user_name" not in st.session_state:
    st.session_state.user_name = None

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# -----------------------------
# Register Function
# -----------------------------
def register(name, email, password, role):
    try:
        response = requests.post( f"{BASE_URL}/register",json={"name": name,"email": email,"password": password,"role": role})
        if response.status_code == 200:
            st.success("Registration Successful. Please Login.")
        else:
            st.error(response.json()["detail"])
    except Exception as e:
        st.error(f"Backend not running: {e}")

# -----------------------------
# Login Function
# -----------------------------
def login(email, password):
    try:
        response = requests.post(f"{BASE_URL}/login",json={"email": email,"password": password})
        st.write(response.status_code)
        
        if response.status_code == 200:
            data = response.json()
            st.write(data)

            st.session_state.token = data["access_token"]
            st.session_state.role = data["role"]
            st.session_state.user_name = data["name"]
            st.session_state.user_id = data["user_id"]

            st.success("Login Successful")
            st.write("Current User ID:", st.session_state.user_id)
            st.rerun()

        else:
            st.error("Invalid Credentials")

    except Exception as e:
        st.error(f"Backend not running: {e}")


# -----------------------------
# Logout
# -----------------------------
def logout():
    st.session_state.token = None
    st.session_state.role = None
    st.session_state.user_name = None
    st.session_state.user_id = None
    st.rerun()

# -----------------------------
# Login / Register Page
# -----------------------------
if not st.session_state.token:
    st.title("🍽️ Restaurant Management System")
    login_tab, register_tab = st.tabs(["🔐 Login", "📝 Register"])

    with login_tab:
        st.subheader("Login")
        login_email = st.text_input("Email",key="login_email")
        login_password = st.text_input("Password",type="password",key="login_password")
        if st.button("Login"):
            login(login_email,login_password)

    with register_tab:
        st.subheader("Register")
        name = st.text_input("Name",key="reg_name")
        email = st.text_input("Email",key="reg_email")
        password = st.text_input("Password",type="password",key="reg_password")
        role = st.selectbox("Role",["admin", "staff"])

        if st.button("Register"):
            try:
                response = requests.post(f"{BASE_URL}/register",json={
                                                                "name": name,
                                                                "email": email,
                                                                "password": password,
                                                                "role": role
                                                            })
                if response.status_code == 200:
                    st.success("Registration Successful. Please Login.")
                else:
                    st.error(response.text)
            except Exception as e:
                st.error(str(e))
    st.stop()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Navigation")
if st.sidebar.button("Logout"):
    logout()

# -----------------------------
# ADMIN DASHBOARD
# -----------------------------
if st.session_state.role == "admin":
    page = st.sidebar.radio("Select",[  "Dashboard",
                                        "Menu Management",
                                        "Orders",
                                        "Users"
                                    ]
                                )
    # Dashboard
    if page == "Dashboard":
        st.title("📊 Admin Dashboard")
        col1, col2, col3 = st.columns(3)
        response = requests.get(f"{BASE_URL}/admindashboard")

        data = response.json()

        col1.metric("Orders",data["total_orders"])
        col2.metric("Revenue",f"₹{data['revenue']}")
        col3.metric("Menu Items",data["menu_count"])
        st.divider()

        st.subheader("Recent Orders")
        recent_df = pd.DataFrame(
            data["recent_orders"]
        )

        st.dataframe(recent_df[
                   [
                    "id",
                    "user_id",
                    "total",
                    "status"
                  ]
            ],
            hide_index=True,
            use_container_width=True
        )
    # Menu Management
    elif page == "Menu Management":
        st.title("🍔 Menu Management")
        item_name = st.text_input("Item Name")
        price = st.number_input("Price",min_value=0)
        if st.button("Add Item"):
            response = requests.post(f"{BASE_URL}/menu",json={"item_name": item_name,"price": price})
            if response.status_code == 200:
                st.success("Item added successfully")
            else: 
                st.error(f"Error: {response.status_code}")       
                st.error(response.text)        
                st.error("Failed to add item")

        st.divider()
        st.subheader("Current Menu")
        response = requests.get(f"{BASE_URL}/menu")
        menu_items = response.json()
        
        #st.dataframe(menu_items)
        for item in menu_items:

            col1, col2, col3, col4 = st.columns([1,4,2,1])

            col1.write(item["id"])
            col2.write(item["item_name"])
            col3.write(f"₹{item['price']}")

            if col4.button("🗑️",key=f"menu_{item['id']}"):
                requests.delete(f"{BASE_URL}/menu/{item['id']}")
                st.success("Item Deleted")
                st.rerun()
    # Orders
    elif page == "Orders":
        st.title("📦 Orders")
        res = requests.get(f"{BASE_URL}/all-orders")
        orders = res.json()

        if orders:
            df = pd.DataFrame(orders)
            st.dataframe(
                df[
                    [
                        "id",
                        "user_id",
                        "total",
                        "status"
                    ]
                ],
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("No Orders Found")

    # Users
    elif page == "Users":
        st.title("👥 User Management")
        with st.form("create_user_form"):

            name = st.text_input("Name")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            role = st.selectbox("Role", ["staff", "admin"])

            submitted = st.form_submit_button("Create User")

            if submitted:
                response = requests.post(f"{BASE_URL}/register",json={
                                                                        "name": name,
                                                                        "email": email,
                                                                        "password": password,
                                                                        "role": role
                                                                    })
                if response.status_code == 200:
                    st.success("User created successfully")
                    for key in ["create_user_name", "create_user_email","create_user_password","create_user_role"]:
                        if key in st.session_state:
                            del st.session_state[key]
                            st.rerun()
                else:
                    st.error("Failed to create user")

        st.divider()
        st.subheader("Current Users")
        res = requests.get(f"{BASE_URL}/users")
        users = res.json()
      #  df = pd.DataFrame(users)[["id","name","email","role"]]
      #  st.dataframe(df,hide_index=True,use_container_width=True)
        for user in users:
            col1, col2, col3, col4, col5 = st.columns([1, 2, 3, 1, 1])
            col1.write(user["id"])
            col2.write(user["name"])
            col3.write(user["email"])
            col4.write(user["role"])

            if col5.button("🗑️",key=f"delete_{user['id']}"):
                st.session_state.delete_user_id = user["id"]

        if "delete_user_id" in st.session_state:
            st.warning(f"Delete user ID {st.session_state.delete_user_id}?")
            c1, c2 = st.columns(2)

            if c1.button("Yes Delete"):
                requests.delete(f"{BASE_URL}/users/{st.session_state.delete_user_id}")
                del st.session_state["delete_user_id"]
                st.success("User Deleted")
                st.rerun()

            if c2.button("Cancel"):
                del st.session_state["delete_user_id"]
                st.rerun()
# -----------------------------
# STAFF DASHBOARD
# -----------------------------
elif st.session_state.role == "staff":
    page = st.sidebar.radio("Select",["Dashboard","Create Order","My Orders"])
    if page == "Dashboard":
        st.title("🏠 Staff Dashboard")
        st.info(f"Welcome {st.session_state.user_name}")

    elif page == "Create Order":
        st.title("🛒 Create Order")
        res = requests.get(f"{BASE_URL}/menu")
        menu_items = res.json()
        cart = []

        for item in menu_items:
            qty = st.number_input(
                f"{item['item_name']} (₹{item['price']})",
                min_value=0,
                value=0,
                key=f"menu_{item['id']}"
            )

            if qty > 0:
                cart.append({
                    "menu_id": item["id"],
                    "item_name": item["item_name"],
                    "price": float(item["price"]),
                    "qty": qty
                })
        total = 0

        for item in cart:
            total += item["price"] * item["qty"]
        st.subheader(f"Total Amount: ₹{total}")
        if st.button("Place Order"):
            payload = {
                "user_id": st.session_state.user_id,
                "items": [
                    {
                        "menu_id": item["menu_id"],
                        "qty": item["qty"]
                    }
                    for item in cart
                ]
            }

            response = requests.post(
                f"{BASE_URL}/orders",
                json=payload
            )

            if response.status_code == 200:
                result = response.json()
                st.balloons()
                st.success(f"✅ Order #{result['order_id']} placed successfully!")
                st.info(f"💰 Total Bill: ₹{result['total']}")

    # My Orders
    elif page == "My Orders":
        st.title("📋 My Orders")
        res = requests.get(f"{BASE_URL}/orders/{st.session_state.user_id}")
        orders = res.json()

        if orders:
            st.subheader(f"Total Orders: {len(orders)}")

            for order in orders:
                with st.container(border=True):
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Order ID",order["id"])
                    col2.metric("Total",f"₹{order['total']}")
                    col3.metric("Status",order["status"])

                    with st.expander("🍽 View Items"):
                        items_res = requests.get(f"{BASE_URL}/order-items/{order['id']}")
                        items = items_res.json()

                        for item in items:
                            menu = item["menu"]
                            item_name = menu["item_name"]
                            price = float(menu["price"])
                            qty = item["qty"]

                            subtotal = price * qty
                            st.write(f"• {item_name} | ₹{price} × {qty} = ₹{subtotal}")
        else:
            st.info("No Orders Found")
else:
    st.error("Unauthorized Access")