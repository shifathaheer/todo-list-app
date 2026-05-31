import streamlit as st
from database import *

st.title("📝 To-Do List")

task = st.text_input("Enter a task")

if st.button("Add Task"):
    if task:
        add_task(task)
        st.success("Task Added!")

st.subheader("Tasks")

tasks = get_tasks()

for task in tasks:

    col1, col2, col3 = st.columns([4,1,1])

    with col1:
        st.write(
            f"{task[0]} - {task[1]} ({task[2]})"
        )

    with col2:
        if st.button(
            "✓",
            key=f"complete{task[0]}"
        ):
            complete_task(task[0])
            st.rerun()

    with col3:
        if st.button(
            "🗑",
            key=f"delete{task[0]}"
        ):
            delete_task(task[0])
            st.rerun()