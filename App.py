import streamlit as st

st.set_page_config(page_title="AI Barista", page_icon="☕")

st.title("☕ AI Barista")
st.write("Your customer-facing coffee assistant")

menu = {
    "Espresso": "Strong and rich coffee",
    "Cappuccino": "Espresso with steamed milk and foam",
    "Latte": "Smooth espresso with steamed milk",
    "Americano": "Espresso with hot water",
    "Cold Coffee": "Chilled coffee served cold"
}

question = st.text_input("What would you like to know about our coffee?")

if question:
    q = question.lower()

    if "menu" in q or "coffee" in q or "drink" in q:
        st.write("Here are our drinks:")
        for name, description in menu.items():
            st.write(f"**{name}** — {description}")
    elif "strong" in q:
        st.write("I recommend an **Espresso** — it is strong and rich.")
    elif "milk" in q:
        st.write("I recommend a **Latte** or **Cappuccino**, both made with milk.")
    elif "cold" in q:
        st.write("Try our **Cold Coffee**!")
    else:
        st.write("I can help you choose from our coffee menu. Ask me about our drinks!")
