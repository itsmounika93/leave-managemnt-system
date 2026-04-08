import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000/employees/"

st.title("Leave Management System")

# Create Employee

st.header("Create Employees")

name = st.text_input("Name")
email = st.text_input("Email")

if st.button("Create Employees"):
    response = requests.post(
        f"{BASE_URL}/employees/",
        params={"name": name, "email": email}
    )
    if response.status_code == 200:
        st.success("Employees Created Successfully")
    else:
        st.error(response.text)

# Apply Leave

st.header("Apply Leave")

emp_id = st.number_input("Employees ID", min_value=1)
leave_type = st.text_input("Leave Type")
start_date = st.date_input("Start Date")
end_date = st.date_input("End Date")
reason = st.text_input("Reason")

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if st.button("Apply") and not st.session_state.submitted:

    res = requests.post(
        "http://127.0.0.1:8000/employees/",
        json={
            "name": name,
            "email": email
    }
)
    '''f"{BASE_URL}/leave/",
            json={
            "employee_id": emp_id,
            "leave_type": leave_type,
            "start_date": str(start_date),
            "end_date": str(end_date),
            "reason": reason'''
        
    

    st.session_state.submitted = True

    if res.status_code != 200:
        '''st.error(res.json()["detail"])'''
        st.write("Status:", res.status_code)
        st.write("Response:", res.text)
    else:
        st.success("Leave Applied Successfully")

# View Employees

st.header("All Employees")

if st.button("Load Employees"):
    response = requests.get(f"{BASE_URL}/employees/")
    if response.status_code == 200:
        st.json(response.json())

# View Leaves

st.header("All Leaves")

if st.button("Load Leaves"):
    response = requests.get(f"{BASE_URL}/leaves/")
    if response.status_code == 200:
        st.json(response.json())

# Update Leave Status

st.header("Update Leave Status")

leave_id = st.number_input("Leave ID", min_value=1, key="leave")
status = st.selectbox("Status", ["Pending", "Approved", "Rejected"])

if st.button("Update Status"):
    response = requests.put(
        f"{BASE_URL}/leave/{leave_id}",
        params={"status": status}
    )
    if response.status_code == 200:
        st.success("Leave Updated Successfully")
    else:
        st.error(response.text)