import streamlit as st
import pandas as pd
from datetime import datetime

# --- APP CONFIG ---
st.set_page_config(page_title="Client Relationship Prototype", layout="wide")

# --- MOCK DATABASE (In a real app, this would be a CSV or SQL) ---
if 'clients' not in st.session_state:
    st.session_state.clients = [
        {"id": 1, "name": "Acme Corp", "status": "Active", "next_touch": "2024-05-01"},
        {"id": 2, "name": "Globex", "status": "Dormant", "next_touch": "2023-12-10"}
    ]
if 'history' not in st.session_state:
    st.session_state.history = [
        {"client_id": 1, "date": "2024-03-01", "note": "Initial meeting. **Very interested** in the new rollout.", "link": "https://jira.com/ACME-1"},
        {"client_id": 1, "date": "2024-02-15", "note": "Follow up email sent.", "link": ""}
    ]

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("CRM Navigation")
view_mode = st.sidebar.radio("View Status:", ["Active", "Dormant"])

# --- MAIN INTERFACE ---
st.title(f"🚀 {view_mode} Clients")

# Filtered list based on toggle
filtered_clients = [c for c in st.session_state.clients if c['status'] == view_mode]

for client in filtered_clients:
    with st.expander(f"🏢 {client['name']}"):
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("History (Newest First)")
            # Sort history reverse chronological
            client_history = [h for h in st.session_state.history if h['client_id'] == client['id']]
            client_history.sort(key=lambda x: x['date'], reverse=True)
            
            for entry in client_history:
                st.markdown(f"**{entry['date']}**")
                st.markdown(entry['note'])
                if entry['link']:
                    st.caption(f"[Jira Ticket]({entry['link']})")
                st.divider()

        with col2:
            st.subheader("Status & Touches")
            next_t = datetime.strptime(client['next_touch'], '%Y-%m-%d').date()
            is_overdue = next_t < datetime.now().date()
            
            if is_overdue:
                st.error(f"🚨 OVERDUE: {client['next_touch']}")
            else:
                st.success(f"📅 Next Touch: {client['next_touch']}")
            
            if st.button(f"Delete {client['name']}", key=f"del_{client['id']}"):
                st.warning("Logic to delete would go here!")

# --- ADD NEW NOTE FORM ---
st.sidebar.divider()
st.sidebar.subheader("Add History Note")
with st.sidebar.form("new_note"):
    target_client = st.selectbox("Select Client", [c['name'] for c in st.session_state.clients])
    note_date = st.date_input("Date")
    note_text = st.text_area("Note (Use **bold** or *italics*)")
    note_link = st.text_input("Link (Jira/Docs)")
    submit = st.form_submit_button("Add to History")