import streamlit as st

st.set_page_config(page_title="Pooja's Coffee Shop", page_icon="☕")
st.title("☕ Pooja's Coffee Shop")
st.write("Welcome! Please order your favourite coffee.")

name = st.text_input("What is your name?")
coffee = st.selectbox("Which coffee would you like?", ["Filter Coffee", "Cappuccino", "Cold Coffee", "Masala Tea"])
sugar = st.slider("How much sugar?", 0, 5, 2)
qty = st.number_input("How many cups?", 1, 10, 1)

if st.button("Place Order"):
    st.success(f"Thank you {name}! {qty} cup(s) of {coffee} is being prepared. Sugar level: {sugar}")
    st.balloons()
