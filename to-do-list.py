import streamlit as st

# Page settings
st.set_page_config(page_title="To-Do List", page_icon="📝")

# Title
st.title("📝 Simple To-Do List")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add new task
new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip() != "":
        st.session_state.tasks.append(new_task)
        st.success("Task added successfully!")
        st.snow()
    else:
        st.warning("Please enter a valid task")

# Display tasks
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

