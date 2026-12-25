import streamlit as st

try:
    from supabase import create_client, Client
    st.write("Supabase package imported successfully!")

    supabase: Client = create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

except Exception as e:
    st.error(f"Supabase Error: {type(e).__name__}: {e}")
    raise