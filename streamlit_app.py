import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title(" Cineverse - Movie Management App")


menu = ["View Movies", "Add Movie", "Update Movie", "Delete Movie"]
choice = st.sidebar.selectbox("Menu", menu)


if choice == "View Movies":
    st.header("All Movies")
    if st.button("Load Movies"):
        try:
            response = requests.get(f"{BASE_URL}/movies/")
            if response.status_code == 200:
                movies = response.json()
                if movies:
                    st.table(movies)
                else:
                    st.info("No movies found.")
            else:
                st.error(f"Failed to load movies: {response.status_code}")
        except Exception as e:
            st.error(f"Error connecting to backend: {e}")


elif choice == "Add Movie":
    st.header("Add a New Movie")
    with st.form(key="add_movie_form"):
        title = st.text_input("Title")
        author = st.text_input("Author")
        year = st.number_input("Year", min_value=0, step=1)
        genre = st.text_input("Genre")
        rating = st.number_input("Rating", min_value=0.0, max_value=10.0, step=0.1)
        submitted = st.form_submit_button("Add Movie")

        if submitted:
            data = {"title": title, "author": author, "year": year, "genre": genre, "rating": rating}
            try:
                response = requests.post(f"{BASE_URL}/movies/",data=data)
                if response.status_code == 200:
                    st.success("Movie added successfully!")
                else:
                    st.error(f"Failed to add movie: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")


elif choice == "Update Movie":
    st.header("Update a Movie")
    with st.form(key="update_movie_form"):
        movie_id = st.number_input("Movie ID to Update", min_value=1, step=1)
        title_u = st.text_input("New Title")
        author_u = st.text_input("New Author")
        year_u = st.number_input("New Year", min_value=0, step=1)
        genre_u = st.text_input("New Genre")
        rating_u = st.number_input("New Rating", min_value=0.0, max_value=10.0, step=0.1)
        update_submitted = st.form_submit_button("Update Movie")

        if update_submitted:
            data = {"title": title_u, "author": author_u, "year": year_u, "genre": genre_u, "rating": rating_u}
            try:
                response = requests.put(f"{BASE_URL}/movies/{movie_id}", json=data)
                if response.status_code == 200:
                    st.success("Movie updated successfully!")
                elif response.status_code == 404:
                    st.warning("Movie not found.")
                else:
                    st.error(f"Failed to update movie: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")


elif choice == "Delete Movie":
    st.header("Delete a Movie")
    with st.form(key="delete_movie_form"):
        del_id = st.number_input("Movie ID to Delete", min_value=1, step=1)
        delete_submitted = st.form_submit_button("Delete Movie")
        if delete_submitted:
            try:
                response = requests.delete(f"{BASE_URL}/movies/{del_id}")
                if response.status_code == 200:
                    st.success("Movie deleted successfully!")
                elif response.status_code == 404:
                    st.warning("Movie not found.")
                else:
                    st.error(f"Failed to delete movie: {response.status_code}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")
