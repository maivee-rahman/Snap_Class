import streamlit as st
from supabase import create_client

SUPABASE_URL = st.secrets["SUPABASE_URL"]

# Normal client
supabase = create_client(
    SUPABASE_URL,
    st.secrets["SUPABASE_KEY"]
)

# Privileged backend client
supabase_admin = create_client(
    SUPABASE_URL,
    st.secrets["SUPABASE_SECRET_KEY"]
)