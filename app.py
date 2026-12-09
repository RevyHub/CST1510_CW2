from auth import register_user, login_user, get_user
from database import (
    create_tables,
    add_favourite,
    get_favourites,
    update_favourite,
    delete_favourite
)
from pathlib import Path
import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).resolve().parent / "DATA" / "raw.csv"
create_tables()
st.set_page_config(page_title="COVID Analytics Dashboard", page_icon="📊", layout="wide")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if not st.session_state.logged_in:
    st.subheader("Welcome! Please log in or register.")
    login_tab, register_tab = st.tabs(["Login", "Register"])
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_button = st.form_submit_button("Login")
            if login_button:
                if not username.strip() or not password:
                    st.error("Please enter your username and password.")
                    st.stop()
                success, message = login_user(username.strip(), password)
                if success:
                    user = get_user(username.strip())
                    if user is not None:
                        st.session_state.logged_in = True
                        st.session_state.user_id = user.user_id
                        st.rerun()
                    else:
                        st.error("Could not retrieve user account.")
                else:
                    st.error(message)
    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password", type="password")
            register_button = st.form_submit_button("Register")
            if register_button:
                if not new_username.strip() or not new_password:
                    st.error("Username and password are required.")
                else:
                    success, message = register_user(new_username.strip(), new_password)
                    if success:
                        st.success(message + " Please log in.")
                    else:
                        st.error(message)
    st.stop()

with st.sidebar:
    st.success("Logged in successfully")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.rerun()

st.title("COVID Analytics Dashboard")
st.write("Explore COVID-19 statistics from countries around the world.")
st.caption(
    "Data source: disease.sh COVID-19 API. "
    "Statistics represent the saved dataset snapshot, "
    "not necessarily current COVID-19 figures."
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)
try:
    df = load_data()

except (FileNotFoundError, pd.errors.EmptyDataError) as error:
    st.error(f"Could not load COVID data: {error}")
    st.stop()
st.subheader("COVID Cases by Continent")
continent_cases = df.groupby("continent")["cases"].sum()
st.bar_chart(continent_cases)
st.subheader("Global COVID-19 Statistics")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Cases", f"{df['cases'].sum():,}")
with col2:
    st.metric("Total Deaths", f"{df['deaths'].sum():,}")
with col3:
    st.metric("Countries Recorded", len(df))
st.subheader("COVID-19 Country Data")
st.dataframe(df, use_container_width=True)
st.subheader("Top 10 Countries by COVID Cases")
top_countries = df.nlargest(10, "cases")
st.bar_chart(top_countries.set_index("country")["cases"])
st.divider()
st.header("My Favourite Countries")
with st.form("add_favourite_form"):
    country = st.selectbox("Choose a country", sorted(df["country"].dropna().unique()))
    notes = st.text_area("Notes")
    submitted = st.form_submit_button("Add Favourite")
    if submitted:
        success, message = add_favourite(st.session_state.user_id, country, notes)
        if success:
            st.success(message)
            st.rerun()
        else:
            st.error(message)
favourites = get_favourites(st.session_state.user_id)

if favourites:
    st.subheader("Saved Countries")
    for favourite_id, country, notes in favourites:
        with st.expander(f"{country}"):
            st.write(f"Current notes: {notes}")
            with st.form(f"edit_form_{favourite_id}"):
                updated_notes = st.text_area("Edit notes", value=notes or "", key=f"notes_{favourite_id}")
                save_button = st.form_submit_button("Save Changes")
                if save_button:
                    success, message = update_favourite(st.session_state.user_id, favourite_id, updated_notes)
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

            if st.button("Delete Favourite", key=f"delete_{favourite_id}"):
                success, message = delete_favourite(st.session_state.user_id, favourite_id)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
else:
    st.info("You haven't saved any favourite countries yet.")