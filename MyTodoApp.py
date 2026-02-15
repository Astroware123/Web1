import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Simple Todo App", page_icon="✅", layout="centered")
st.title("My To Do App")

if "todos" not in st.session_state:
    st.session_state.todos = []

tab1, tab2, tab3 = st.tabs(["Tab1", "Tab2", "Tab3"])

myList = []

with tab1:
    st.write("This is my very own To-Do-App that was created by me")
    st.header("Add New Todo")
    with st.form("Add Todo"):
        new_todo = st.text_input(
            "What do you need to do?", placeholder="Enter your todo here..."
        )
        Priority = st.selectbox("Priority:", ["Low", "Medium", "High"])
        Submitted = st.form_submit_button("Add Todo")

    if Submitted and new_todo.strip():
        todo_item = {
            "task": new_todo.strip(),
            "priority": Priority,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "id": len(st.session_state.todos) + 1
        }
        st.session_state.todos.append(todo_item)
        st.success(f"✅ Added: {new_todo}")

    st.header("Your Todo")

    if not st.session_state.todos:
        st.info("No todos yet! Add one above to get started")
    else:
        col1, col2 = st.columns(2)
        with col1:
            show_completed = st.checkbox("Show completed todos", value = True)
        with col2:
            if st.button("Clear All Completed"):
                st.session_state.todos = [
                    todo for todo in st.session_state.todos if not todo["Completed"]
                ]
                st.rerun()
        #Display Todos
        for todo in st.session_state.todos:
            if not show_completed and todo["Completed"]:
                continue

            todo_class = "todo-item completed" if todo["Completed"] else "todo-item"

            with st.container():
                st.markdown(f'<div class = "{todo_class}">', unsafe_allow_html=True)

                col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

                with col1:
                    if todo["Completed"]:
                        st.markdown(f"~~{todo['task']}~~")
                    else:
                        st.wirte(todo["task"])
                    st.caption(f"Created: {todo['created_at']}") 

                with col2:
                    #Priority Badge
                    priority_colors = {"Low": "💚", "Medium": "🔵", "High": "🔴"}   
                    st.write(f"{priority_colors[todo['priority']]}, {todo['priority']}")

                with col3:
                    #Toggle completion
                    if st.button(
                        "✅" if not todo["Completed"] else "🚫", key=f"toggle_{todo['id']}"
                    ):
                        todo["Completed"]= not todo["Completed"]
                        st.rerun()
    

with tab2:
    st.write("Still in progress")
    st.file_uploader("Drag file here")

with tab3:
    st.write("Still in progress")