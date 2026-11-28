import streamlit as st

# 1. Sample Historical Reference Data (Vegetable Price & Stock Demand)
TRAINING_DATA = [
    {"item": "Tomato", "price": 40, "stock": 15, "is_weekend": 1, "action": "High - Restock Urgently"},
    {"item": "Onion", "price": 35, "stock": 50, "is_weekend": 0, "action": "Normal - Hold"},
    {"item": "Potato", "price": 25, "stock": 80, "is_weekend": 0, "action": "Low - Discount"},
    {"item": "Spinach", "price": 20, "stock": 5, "is_weekend": 1, "action": "High - Restock Urgently"},
    {"item": "Carrot", "price": 45, "stock": 30, "is_weekend": 0, "action": "Normal - Hold"},
    {"item": "Tomato", "price": 85, "stock": 10, "is_weekend": 1, "action": "High - Restock Urgently"},
    {"item": "Onion", "price": 75, "stock": 12, "is_weekend": 1, "action": "High - Restock Urgently"},
    {"item": "Spinach", "price": 15, "stock": 40, "is_weekend": 0, "action": "Low - Discount"},
]

VALID_ITEMS = ["Tomato", "Onion", "Potato", "Spinach", "Carrot"]

# 2. Intelligent Feature with Error Handling & Nearest-Neighbor Scoring
def predict_vegetable_strategy(item: str, price: float, stock: float, is_weekend: int) -> dict:
    """Predicts stock/pricing action with strict input validation and intelligent alerts."""
    try:
        # Error Handling: Validate inputs
        if item not in VALID_ITEMS:
            raise ValueError(f"Unsupported vegetable '{item}'. Choose from: {', '.join(VALID_ITEMS)}")
        if price <= 0 or price > 1000:
            raise ValueError("Price must be between ₹1 and ₹1000 per kg.")
        if stock < 0:
            raise ValueError("Stock quantity cannot be negative.")
        if is_weekend not in (0, 1):
            raise ValueError("is_weekend must be 0 (Weekday) or 1 (Weekend).")

        # Weighted similarity scoring against historical records
        best_match = None
        lowest_distance = float("inf")

        for row in TRAINING_DATA:
            item_penalty = 0 if row["item"] == item else 25
            weekend_penalty = 0 if row["is_weekend"] == is_weekend else 15
            price_diff = abs(row["price"] - price) * 0.5
            stock_diff = abs(row["stock"] - stock) * 0.8
            distance = item_penalty + weekend_penalty + price_diff + stock_diff

            if distance < lowest_distance:
                lowest_distance = distance
                best_match = row

        prediction = best_match["action"]
        confidence = max(65.0, min(96.5, 100.0 - (lowest_distance * 0.4)))

        # Intelligent Rule-Based Override (Perishable Spoilage Alert)
        alert = "Standard recommendation."
        if item == "Spinach" and stock > 30 and is_weekend == 0:
            alert = "⚠️ Perishable Alert: Leafy greens spoil fast on weekdays. Bundle or discount immediately."
        elif price >= 75 and stock < 15:
            alert = "📈 Price Spike + Low Stock: Source early from wholesale mandi to protect margins."

        return {
            "status": "Success",
            "prediction": prediction,
            "confidence": f"{confidence:.1f}%",
            "intelligent_insight": alert,
        }

    except ValueError as ve:
        return {"status": "Input Error", "message": str(ve)}
    except Exception as e:
        return {"status": "System Error", "message": f"Unexpected failure: {str(e)}"}

# 3. Interactive Streamlit UI Demo
st.title("🥬 Smart Vegetable Price & Stock Demand Classifier")
st.write("Intelligent Feature: Automated Restock & Spoilage Advisory with Error Handling")

col1, col2 = st.columns(2)
with col1:
    selected_item = st.selectbox("Select Vegetable", VALID_ITEMS + ["Dragonfruit (Test Invalid)"])
    price_input = st.number_input("Today's Market Price (₹/kg)", value=45.0)
with col2:
    stock_input = st.number_input("Current Inventory (kg)", value=12.0)
    weekend_input = st.selectbox("Day Type", [0, 1], format_func=lambda x: "Weekend (1)" if x == 1 else "Weekday (0)")

if st.button("Run Intelligent Prediction"):
    result = predict_vegetable_strategy(selected_item, price_input, stock_input, weekend_input)
    if result["status"] == "Success":
        st.success(f"**Action:** {result['prediction']} (Confidence: {result['confidence']})")
        st.info(f"**Intelligent Insight:** {result['intelligent_insight']}")
    else:
        st.error(f"**{result['status']}:** {result['message']}")