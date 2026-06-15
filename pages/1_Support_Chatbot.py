import streamlit as st

st.set_page_config(
page_title="MiniStore",
page_icon="🛒",
layout="wide"
)

# -----------------------------

# Product Data

# -----------------------------

products = [
{
"name": "Wireless Headphones",
"price": 2999,
"description": "Premium noise-cancelling Bluetooth headphones.",
"category": "Electronics"
},
{
"name": "Smart Watch",
"price": 4999,
"description": "Track fitness, heart rate, and notifications.",
"category": "Electronics"
},
{
"name": "Running Shoes",
"price": 3499,
"description": "Comfortable and lightweight sports shoes.",
"category": "Fashion"
},
{
"name": "Laptop Backpack",
"price": 1499,
"description": "Water-resistant backpack with laptop compartment.",
"category": "Accessories"
},
{
"name": "Coffee Maker",
"price": 2599,
"description": "Brew fresh coffee in minutes.",
"category": "Home"
},
{
"name": "Desk Lamp",
"price": 899,
"description": "Modern LED lamp with adjustable brightness.",
"category": "Home"
}
]

st.session_state["products"] = products

# -----------------------------

# Custom CSS

# -----------------------------

st.markdown("""

<style>

.title{
    text-align:center;
    font-size:3rem;
    font-weight:bold;
}

.product-card{
    background:white;
    padding:20px;
    border-radius:10px;
    box-shadow:0 2px 10px rgba(0,0,0,.1);
    margin-bottom:20px;
}

.support-btn{
    position:fixed;
    bottom:25px;
    right:25px;
    background:#007bff;
    color:white;
    padding:15px 20px;
    border-radius:50px;
    font-weight:bold;
    text-decoration:none;
    z-index:999;
}

</style>

""", unsafe_allow_html=True)

# -----------------------------

# Sidebar

# -----------------------------

st.sidebar.title("MiniStore")

categories = ["All"] + list(
sorted(set(p["category"] for p in products))
)

selected = st.sidebar.selectbox(
"Category",
categories
)

# Cart Summary

if "cart" not in st.session_state:
st.session_state.cart = []

st.sidebar.subheader("🛒 Cart Summary")
st.sidebar.write(f"Items: {len(st.session_state.cart)}")

total = sum(item["price"] for item in st.session_state.cart)
st.sidebar.write(f"Total: ₹{total}")

# -----------------------------

# Header

# -----------------------------

st.markdown(
"<div class='title'>🛒 MiniStore</div>",
unsafe_allow_html=True
)

st.markdown(
"""

### Welcome to MiniStore

Find quality products at affordable prices.
Browse our featured collection below.
"""
)

# -----------------------------

# Product Filtering

# -----------------------------

if selected == "All":
filtered = products
else:
filtered = [
p for p in products
if p["category"] == selected
]

# -----------------------------

# Product Grid

# -----------------------------

cols = st.columns(3)

for idx, product in enumerate(filtered):

```
with cols[idx % 3]:

    st.markdown(
    f"""
    <div class="product-card">
    <h4>{product['name']}</h4>
    <p><b>₹{product['price']}</b></p>
    <p>{product['description']}</p>
    <p>Category: {product['category']}</p>
    </div>
    """,
    unsafe_allow_html=True
    )

    if st.button(
        "Add to Cart",
        key=product["name"]
    ):
        st.session_state.cart.append(product)
```

# -----------------------------

# Floating Support Button

# -----------------------------

st.markdown(
""" <a href="/Support_Chatbot"
class="support-btn">
💬 Support </a>
""",
unsafe_allow_html=True
)
