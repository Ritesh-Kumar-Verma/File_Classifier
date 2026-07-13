import streamlit as st
from tkinter import Tk, filedialog
import time
from organizer.Organizer import Organizer

st.title("Welcome to File Organiser")

def get_folder_path():
    root = Tk()
    root.withdraw()

    root.attributes("-topmost", True)
    root.after(100, lambda: root.attributes("-topmost", False))

    folder_path = filedialog.askdirectory(parent=root)

    root.destroy()
    return folder_path

col1, col2 = st.columns(2)
if "source_path" not in st.session_state:
    st.session_state.source_path = ""
if "destination_path" not in st.session_state:
    st.session_state.destination_path = ""

with col1:
    if st.button("Select Source Folder"):
        st.session_state.source_path = get_folder_path()
    st.write("Selected Source  Folder:")
    st.write(st.session_state.source_path)
        
with col2:
    if st.button("Select Destination Folder"):
        st.session_state.destination_path = get_folder_path()
    st.write("Selected Destination Folder")
    st.write(st.session_state.destination_path)

with col1:
    organise_type = st.radio(
        "Organise Based on:",
        ["Date","File Type"]
    )
with col2:    
    organise_mode = st.radio(
        "Copy or Cut",
        ["Copy","Cut"]
    )
    
if(organise_type == 'Date'):    
    with col1:
        date_of = st.radio(
            "Date of",
            ["accessed","modified","created"]
        )


org = Organizer()
copy = organise_mode == "Copy"
message = "Copying files..." if copy else "Moving files..."
if st.button("Organise"):
    if(not st.session_state.source_path or not st.session_state.destination_path ):
        st.error("Please select both source and destination folders.")    
    else:    
        with st.spinner(message):
            try:
                if organise_type == "Date":
                    org.organize_with_date(
                        st.session_state.source_path,
                        st.session_state.destination_path,
                        copy=copy,
                        date_type=date_of
                    )
                else:
                    org.organize_with_type(
                        st.session_state.source_path,
                        st.session_state.destination_path,
                        copy=copy
                    )

                st.success("Files organized successfully!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
        
             
