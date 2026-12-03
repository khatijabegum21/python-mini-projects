import streamlit as st
st.set_page_config(page_title="To-Do List", page_icon="📝")

st.title("📝 Simple To-Do List")
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://img.freepik.com/free-vector/list-social-media-story-template_53876-114936.jpg?semt=ais_incoming&w=740&q=80");
        background-color: blue;
        background-size: cover;
        font-family: 'times new roman',times,serif;
        color: purple;
        text-align: center;
    }
    h1, h2, h3, h4, h5, h6 {
        color: white;
    }

    p, label, div {
        color:blue;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "tasks" not in st.session_state:
    st.session_state.tasks = []

new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip() != "":
        st.session_state.tasks.append(new_task)
        st.success("Task added successfully!")
        st.balloonsss()
    else:
        st.warning("Please enter a valid task")

st.subheader("Your Tasks")

if len(st.session_state.tasks) == 0:
    st.write("No tasks yet!")
else:
    for i in range(len(st.session_state.tasks)):
        col1, col2 = st.columns([4, 1])

        col1.write(f"{i+1}. {st.session_state.tasks[i]}")

        if col2.button("Delete", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

