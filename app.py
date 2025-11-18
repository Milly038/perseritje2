import streamlit as st 
import  requests
import pandas as pd 


st.title('Project Managment App')

st.header('Add a developer')
dev_name = st.text_input("Developer Name")
dev_experience = st.number_input("Developer Experience (years)", min_value=0, max_value=50,step=1)

if st.button("Create Developer"):
    dev_data = {"name":dev_name, "experience":dev_experience}
    response = requests.post("https://localhost:8000/developers/", json=dev_data)
    st.json(response.json)

st.header('Add a project')
proj_title = st.text_input("Project Title")
proj_description = st.text_anea("Programming Languages (coma seperated)")
lead_dev_name = st.text_input("Lead Developer Name")
lead_dev_experience = st.number_input("Lead Developer Experience (years)", min_value=0, max_value=50,step=1)