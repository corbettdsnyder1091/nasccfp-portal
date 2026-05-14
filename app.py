import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Mobile-First Professional UI
st.set_page_config(page_title="FE Asset Manager", layout="centered")

# Tactical Theme Styling
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #ff4b4b; color: white; }
    .stTextInput>div>div>input { background-color: #262730; color: white; }
    [data-testid="stSidebar"] { background-color: #111; }
    </style>
    """, unsafe_allow_html=True)

st.title("🧯 FE Tactical Asset Manager")
st.caption("NASCCFP Field Entry Module")

# Initialize the Custom Spreadsheet if it doesn't exist
CSV_FILE = "extinguisher_inventory.csv"
if not os.path.exists(CSV_FILE):
    df = pd.DataFrame(columns=["Timestamp", "Building", "Serial_Number", "Make_Model", "Status", "Inspector"])
    df.to_csv(CSV_FILE, index=False)

# Navigation Module
menu = st.sidebar.selectbox("Menu", ["Scanner Entry", "View Daily Log", "Export Data"])

if menu == "Scanner Entry":
    st.subheader("🆕 New Inspection Entry")
    
    with st.form("entry_form", clear_on_submit=True):
        # Data entry fields designed for high-speed field work
        bldg = st.text_input("Building Number")
        serial = st.text_input("Serial Number")
        
        # Manufacturer Selection
        make = st.selectbox("Manufacturer", ["Amerex", "Badger", "Kidde", "Buckeye", "Ansul", "Other"])
        
        # Status slider for quick assessment
        status = st.select_slider("Unit Condition", options=["Serviceable", "Minor Defect", "Recharge Req", "Condemned"])
        
        inspector = st.text_input("Inspector ID")
        
        submit = st.form_submit_button("COMMIT TO LOG")
        
        if submit:
            if bldg and serial:
                new_entry = {
                    "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "Building": bldg,
                    "Serial_Number": serial,
                    "Make_Model": make,
                    "Status": status,
                    "Inspector": inspector
                }
                # Update the custom CSV spreadsheet
                log_df = pd.read_csv(CSV_FILE)
                log_df = pd.concat([log_df, pd.DataFrame([new_entry])], ignore_index=True)
                log_df.to_csv(CSV_FILE, index=False)
                st.success(f"Successfully logged Serial {serial} at Bldg {bldg}")
            else:
                st.error("Building and Serial Number are required.")

elif menu == "View Daily Log":
    st.subheader("📝 Today's Activity")
    log_df = pd.read_csv(CSV_FILE)
    if not log_df.empty:
        # Show each entry as a "Record Card" instead of a table
        for i, row in log_df.iloc[::-1].iterrows():
            with st.expander(f"Bldg {row['Building']} - {row['Serial_Number']}"):
                st.write(f"**Manufacturer:** {row['Make_Model']}")
                st.write(f"**Status:** {row['Status']}")
                st.write(f"**Timestamp:** {row['Timestamp']}")
    else:
        st.info("No entries logged in this session yet.")

elif menu == "Export Data":
    st.subheader("💾 Export & Sheets Sync")
    log_df = pd.read_csv(CSV_FILE)
    
    # Download button for local Excel or Google Sheets upload
    csv = log_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="DOWNLOAD CSV FOR EXCEL/SHEETS",
        data=csv,
        file_name=f"FE_Inventory_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
    )
    st.info("Download this file to open it in Excel or upload to your Google Drive.")