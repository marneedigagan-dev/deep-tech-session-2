import streamlit as st

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="MiniStore",
    page_icon="🛒",
    layout="wide"
)

# ---------------------------------
# Custom CSS Styling
# ---------------------------------
st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: bold;
    color: #2c3e50;
}

.subtitle {
    text-align: center;
    color: #7f8c8d;
    margin-bottom: 30px;
}

.product-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.1);
    margin-bottom: 20px;
    min-height: 280px;
}

.product-title {
    font-size: 1.3rem;
    font-weight: bold;
    color: #2c3e50;
}

.product-price {
    font-size: 1.2rem;
    color: #27ae60;
    font-weight: bold;
}

.category-tag {
    background-color: #3498db;
    color: white;
    padding: 4px 10px;
    border-radius: 20px;
    display: inline-block;
    font-size: 0.8rem;
    margin-bottom: 10px;
}

.welcome-box {
    background: linear-gradient(90deg, #3498db, #6dd5fa);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Sample Product Data
# ---------------------------------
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

# ---------------------------------
# Initialize Cart
# ---------------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------------------------
# Sidebar
# ---------------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(
    list(set(product["category"] for product in products))
)

selected_category = st.sidebar.selectbox(
    "Browse Categories",
    categories
)

# Cart Summary
st.sidebar.markdown("---")
st.sidebar.subheader("🛒 Shopping Cart")

cart_count = len(st.session_state.cart)
cart_total = sum(item["price"] for item in st.session_state.cart)

st.sidebar.write(f"Items: **{cart_count}**")
st.sidebar.write(f"Total: **₹{cart_total:,}**")

# ---------------------------------
# Homepage Title
# ---------------------------------
st.markdown(
    '<div class="title">🛒 MiniStore</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your One-Stop Online Shopping Destination</div>',
    unsafe_allow_html=True
)

# ---------------------------------
# Welcome Section
# ---------------------------------
st.markdown("""
<div class="welcome-box">
<h2>Welcome to MiniStore!</h2>
<p>
Discover amazing products at great prices.
Shop electronics, fashion, accessories, and home essentials.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------
# Featured Products Section
# ---------------------------------
st.header("⭐ Featured Products")

# Filter products by category
if selected_category != "All":
    filtered_products = [
        product for product in products
        if product["category"] == selected_category
    ]
else:
    filtered_products = products

# ---------------------------------
# Product Grid Layout
# ---------------------------------
cols = st.columns(3)

for index, product in enumerate(filtered_products):

    with cols[index % 3]:

        st.markdown(f"""
        <div class="product-card">
            <div class="category-tag">{product['category']}</div>
            <div class="product-title">{product['name']}</div>
            <br>
            <div class="product-price">₹{product['price']:,}</div>
            <br>
            <p>{product['description']}</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            f"Add to Cart",
            key=product["name"]
        ):
            st.session_state.cart.append(product)
            st.success(f"{product['name']} added to cart!")

# ---------------------------------
# Footer
# ---------------------------------
st.markdown("---")
st.markdown(
    "<center>© 2026 MiniStore | Demo E-Commerce Website</center>",
    unsafe_allow_html=True
)