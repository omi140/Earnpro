import streamlit as st
import os
import json

# Session state initialize
if "user" not in st.session_state:
    st.session_state.user = None

# --- ADMIN CREDENTIALS ---
ADMIN_EMAIL = "omi529061@gmail.com"
ADMIN_PASSWORD = "Omi0009@"


# Admin login check function
def is_admin():
    if st.session_state.user == ADMIN_EMAIL:
        # user_data.json theke admin password verify kora
        if os.path.exists("user_data.json"):
            with open("user_data.json", "r") as f:
                data = json.load(f)
                # Register kora password-er sathe match korche kina
                if data["users"].get(ADMIN_EMAIL) == ADMIN_PASSWORD:
                    return True
    return False


# --- DYNAMIC NAVIGATION ---
if st.session_state.user is None:
    # Login na thakle Register ar Login
    pg = st.navigation([
        st.Page("pages/1_Register.py", title="Register", icon="📝"),
        st.Page("pages/2_Login.py", title="Login", icon="🔑")
    ])
else:
    # Shadharon user-der jonno pages list
    pages_list = [
        st.Page("pages/3_Dashboard.py", title="Dashboard", icon="📊"),
        st.Page("pages/6_Deposit.py", title="Deposit Funds", icon="📥"),
        st.Page("pages/7_Withdraw.py", title="Withdraw Money", icon="📤"),
        st.Page("pages/4_Play_Game.py", title="Color Game", icon="🎮")
    ]

    # SHUDHU ADMIN EMAIL & PASSWORD MATCH KORLEI Admin Panel add hobe
    if is_admin():
        pages_list.append(st.Page("pages/5_Admin_Panel.py", title="Admin Panel", icon="🛠️"))

    pg = st.navigation(pages_list)

pg.run()