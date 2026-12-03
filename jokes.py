import streamlit as st
import requests

st.title("😃JOKES APP😃")

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://static.vecteezy.com/system/resources/thumbnails/049/151/674/small/smiley-emoji-face-on-yellow-studio-background-photo.jpg");
        background-color: lightgray;
        background-size: cover;
        font-family: 'Arial', sans-serif;
        text-align: center;
        color: blue;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Initialize session state for joke display
if 'joke_fetched' not in st.session_state:
    st.session_state.joke_fetched = False
    st.session_state.joke_data = None

if st.button("😜Get joke"):
    url = "https://official-joke-api.appspot.com/jokes/random"
    response = requests.get(url)
    if response.status_code == 200:
        st.session_state.joke_data = response.json()
        st.session_state.joke_fetched = True
    else:
        st.error("Failed to fetch joke. Try again!")
# Display joke and feedback if fetched
if st.session_state.joke_fetched and st.session_state.joke_data:
    st.write(st.session_state.joke_data["setup"])
    st.write(st.session_state.joke_data["punchline"])
    
    if st.button("🤣liked it🤣"):
        st.success("glad you liked it!")
        st.balloons()
        # Reset for next joke
        st.session_state.joke_fetched = False
    
    if st.button("😐didn't liked it😐"):
        st.error("sorry to hear that!😔")
        st.toast("we will try to do better next time!😔")
        # Reset for next joke
        st.session_state.joke_fetched = False