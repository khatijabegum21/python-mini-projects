import streamlit as st
st.set_page_config(page_title="HOTEL ROOM RESERVATION", page_icon="🏨")
st.title("🏨HOTEL ROOM RESERVATION🏨")
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://play-lh.googleusercontent.com/Pmx1ZIGytYXCFbyAU4GPKwOyU3xvoAHj4cR53A-qW-whsA2wOGpLzUqliBlgVdOt-Q=w3840-h2160-rw");
        background-color: blue;
        background-size: cover;
        fount-family: 'times new roman',times,serif;
        text-color: black;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.write("Welcome to king the land hotel")
name=st.text_input("Enter your name")
gender = st.selectbox("Select Gender", ["", "Male", "Female", "Other"])
aadhaar = st.text_input("Enter Aadhaar Number")
phone = st.text_input("Enter Phone Number")
room_price = {"Single Room": 3000, "Double Room": 5000, "Suite": 20000}
room_type = st.selectbox("Select room type", list(room_price.keys()))
days = st.number_input("Number of days", min_value=1, max_value=20, value=1)
price = room_price[room_type] * days
if st.button("Calculate price"):
    st.write(f"Total price for {days} days in a {room_type} is: ₹{price}")
if st.button("Book Now"):
    if(
        name.strip() == "" or
        gender == "" or
        aadhaar.strip() == "" or
        phone.strip() == "" or
        days <= 0):
        st.error("please fill the details properly")
    else:
        st.success(f"Booking confirmed for {name}!")
        st.toast("Room booked 🏨")
        st.snow()
