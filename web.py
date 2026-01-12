import streamlit as st
import function 


todos =function.get_todo()

def add_todo():
    todo = st.session_state['new_todo'] + '\n'
    todos.append(todo) 
    function.write_todo(todos)

st.title('My Todo App')
st.subheader('This ia my todo app.')
st.write('This app si to increase your produtivity.')

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        function.write_todo(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="Enter a todo:", placeholder='Add new todo...',
               on_change=add_todo , key='new_todo')



