import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title(" Books CRUD App")


menu = ["View Books", "Add Book", "Update Book", "Delete Book"]
choice = st.sidebar.selectbox("Menu", menu)


if choice == "View Books":
    st.header("All Books")
    if st.button("Load Books"):
        try:
            response = requests.get(f"{BASE_URL}/books/")
            if response.status_code == 200:
                books = response.json()
                if books:
                    st.table(books)
                else:
                    st.info("No books found.")
            else:
                st.error(f"Failed to load books: {response.status_code}")
        except Exception as e:
            st.error(f"Error connecting to backend: {e}")


elif choice == "Add Book":
    st.header("Add a New Book")
    with st.form(key="add_book_form"):
        title = st.text_input("Title")
        author = st.text_input("Author")
        year = st.number_input("Year", min_value=0, step=1)
        genre = st.text_input("Genre")
        rating = st.number_input("Rating", min_value=0.0, max_value=10.0, step=0.1)
        submitted = st.form_submit_button("Add Book")

        if submitted:
            data = {"title": title, "author": author, "year": year, "genre": genre, "rating": rating}
            try:
                response = requests.post(f"{BASE_URL}/books/", json=data)
                if response.status_code == 200:
                    st.success("Book added successfully!")
                else:
                    st.error(f"Failed to add book: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")


elif choice == "Update Book":
    st.header("Update a Book")
    with st.form(key="update_book_form"):
        book_id = st.number_input("Book ID to Update", min_value=1, step=1)
        title_u = st.text_input("New Title")
        author_u = st.text_input("New Author")
        year_u = st.number_input("New Year", min_value=0, step=1)
        genre_u = st.text_input("New Genre")
        rating_u = st.number_input("New Rating", min_value=0.0, max_value=10.0, step=0.1)
        update_submitted = st.form_submit_button("Update Book")

        if update_submitted:
            data = {"title": title_u, "author": author_u, "year": year_u, "genre": genre_u, "rating": rating_u}
            try:
                response = requests.put(f"{BASE_URL}/books/{book_id}", json=data)
                if response.status_code == 200:
                    st.success("Book updated successfully!")
                elif response.status_code == 404:
                    st.warning("Book not found.")
                else:
                    st.error(f"Failed to update book: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")


elif choice == "Delete Book":
    st.header("Delete a Book")
    with st.form(key="delete_book_form"):
        del_id = st.number_input("Book ID to Delete", min_value=1, step=1)
        delete_submitted = st.form_submit_button("Delete Book")

        if delete_submitted:
            try:
                response = requests.delete(f"{BASE_URL}/books/{del_id}")
                if response.status_code == 200:
                    st.success("Book deleted successfully!")
                elif response.status_code == 404:
                    st.warning("Book not found.")
                else:
                    st.error(f"Failed to delete book: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")
