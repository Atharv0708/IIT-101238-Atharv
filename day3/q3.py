
import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Create CSV files
if not os.path.exists("users.csv"):
    pd.DataFrame(columns=["userid", "password"]).to_csv("users.csv", index=False)

if not os.path.exists("userfiles.csv"):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv("userfiles.csv", index=False)

# Session state
if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:

    menu = st.sidebar.selectbox("Menu", ["Home", "Login", "Register"])

    if menu == "Home":
        st.title("Welcome to CSV App")

    elif menu == "Register":
        st.title("Register")
        uid = st.text_input("User ID")
        pwd = st.text_input("Password", type="password")

        if st.button("Register"):
            users = pd.read_csv("users.csv")

            if uid and pwd and uid not in users["userid"].values:
                users.loc[len(users)] = [uid, pwd]
                users.to_csv("users.csv", index=False)
                st.success("Registered Successfully")
            else:
                st.error("Invalid or existing User ID")

    elif menu == "Login":
        st.title("Login")

        uid = st.text_input("User ID")
        pwd = st.text_input("Password", type="password")

        if st.button("Login"):
            users = pd.read_csv("users.csv")

            users["userid"] = users["userid"].astype(str).str.strip()
            users["password"] = users["password"].astype(str).str.strip()

            uid = uid.strip()
            pwd = pwd.strip()

            user = users[
                (users["userid"] == uid) &
                (users["password"] == pwd)
            ]

            if not user.empty:
                st.session_state.login = True
                st.session_state.uid = uid
                st.success("Login Successful!")
                st.rerun()
            else:
                st.error("Invalid User ID or Password")


else:

    menu = st.sidebar.selectbox(
        "Menu", ["Explore CSV", "See History", "Logout"]
    )

    if menu == "Explore CSV":
        st.title("Explore CSV")

        file = st.file_uploader("Upload CSV", type=["csv"])

        if file:
            df = pd.read_csv(file)
            st.dataframe(df)

            history = pd.read_csv("userfiles.csv")
            history.loc[len(history)] = [
                st.session_state.uid,
                file.name,
                datetime.now()
            ]
            history.to_csv("userfiles.csv", index=False)

            st.success("File Uploaded")

    elif menu == "See History":
        st.title("Upload History")

        history = pd.read_csv("userfiles.csv")
        data = history[
            history["userid"] == st.session_state.uid
        ]
        st.dataframe(data)

    elif menu == "Logout":
        st.session_state.login = False
        st.success("Thank You!")
        st.rerun()
