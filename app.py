import streamlit as st
import requests

st.title("Personal Notes Manager")

title = st.text_input("Title")
content = st.text_area("Content")

if st.button("Add Note"):
    requests.post("http://127.0.0.1:8000/notes", json={"title": title, "content": content})
    st.success("Note added!")

notes = requests.get("http://127.0.0.1:8000/notes").json()
for note in notes:
    st.subheader(note["title"])
    st.write(note["content"])
