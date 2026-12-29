
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

FILE = "students.csv"

# Load student data
def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=[
        "Student ID", "Full Name", "DOB", "Gender",
        "Email", "Mobile", "Address", "City", "State",
        "PIN Code", "College", "Department", "Course",
        "Year", "Percentage", "Admission Number",
        "Parent Name", "Parent Contact", "Blood Group",
        "Skills", "Hobbies"
    ])

if "students" not in st.session_state:
    st.session_state.students = load_data()

df = st.session_state.students

st.title("🎓 Student Management System")
st.write("Manage complete student information")

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Option",
    [
        "Dashboard",
        "Add Student",
        "View Students",
        "Search Student",
        "Update Student",
        "Delete Student"
    ]
)

# Save data
def save_data():
    st.session_state.students.to_csv(FILE, index=False)

# DASHBOARD
if page == "Dashboard":

    st.header("📊 Student Dashboard")

    total = len(df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total)
    col2.metric(
        "Male Students",
        len(df[df["Gender"] == "Male"])
    )
    col3.metric(
        "Female Students",
        len(df[df["Gender"] == "Female"])
    )

    st.subheader("Student Records")

    if not df.empty:
        st.dataframe(df, use_container_width=True)

        st.subheader("Department Statistics")
        st.bar_chart(df["Department"].value_counts())
    else:
        st.info("No student records available.")

# ADD STUDENT
elif page == "Add Student":

    st.header("➕ Student Registration Form")

    with st.form("student_form"):

        st.subheader("Personal Information")

        c1, c2 = st.columns(2)

        with c1:
            sid = st.text_input("Student ID")
            name = st.text_input("Full Name")
            dob = st.date_input("Date of Birth")
            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other"]
            )
            email = st.text_input("Email ID")
            mobile = st.text_input("Mobile Number")

        with c2:
            address = st.text_area("Address")
            city = st.text_input("City")
            state = st.text_input("State")
            pin = st.text_input("PIN Code")
            blood = st.selectbox(
                "Blood Group",
                ["Unknown", "A+", "A-", "B+", "B-",
                 "O+", "O-", "AB+", "AB-"]
            )

        st.subheader("Academic Information")

        c3, c4 = st.columns(2)

        with c3:
            college = st.text_input("College Name")
            department = st.selectbox(
                "Department",
                ["AI & DS", "CSE", "ECE", "EEE",
                 "Mechanical", "Civil", "Other"]
            )
            course = st.text_input("Course")
            year = st.selectbox(
                "Year of Study",
                ["1st Year", "2nd Year",
                 "3rd Year", "4th Year"]
            )
            percentage = st.number_input(
                "Academic Percentage",
                min_value=0.0,
                max_value=100.0
            )

        with c4:
            admission = st.text_input("Admission Number")
            parent = st.text_input("Parent Name")
            parent_contact = st.text_input(
                "Parent Contact Number"
            )
            skills = st.text_area("Skills")
            hobbies = st.text_area("Hobbies")

        submit = st.form_submit_button("Register Student")

        if submit:

            if not sid.strip() or not name.strip():
                st.error("Student ID and Name are required.")

            elif not mobile.isdigit() or len(mobile) != 10:
                st.error("Enter a valid 10-digit mobile number.")

            elif not email.strip() or "@" not in email:
                st.error("Enter a valid email address.")

            elif sid in df["Student ID"].astype(str).values:
                st.error("Student ID already exists.")

            else:
                new_student = {
                    "Student ID": sid,
                    "Full Name": name,
                    "DOB": str(dob),
                    "Gender": gender,
                    "Email": email,
                    "Mobile": mobile,
                    "Address": address,
                    "City": city,
                    "State": state,
                    "PIN Code": pin,
                    "College": college,
                    "Department": department,
                    "Course": course,
                    "Year": year,
                    "Percentage": percentage,
                    "Admission Number": admission,
                    "Parent Name": parent,
                    "Parent Contact": parent_contact,
                    "Blood Group": blood,
                    "Skills": skills,
                    "Hobbies": hobbies
                }

                new_df = pd.DataFrame([new_student])

                st.session_state.students = pd.concat(
                    [df, new_df],
                    ignore_index=True
                )

                save_data()

                st.success("Student registered successfully!")
                st.balloons()

# VIEW STUDENTS
elif page == "View Students":

    st.header("👨‍🎓 All Student Details")

    if not df.empty:
        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Student Records",
            csv,
            "student_details.csv",
            "text/csv"
        )
    else:
        st.warning("No student records found.")

# SEARCH STUDENT
elif page == "Search Student":

    st.header("🔍 Search Student")

    sid = st.text_input("Enter Student ID")

    if st.button("Search"):

        result = df[
            df["Student ID"].astype(str) == sid
        ]

        if not result.empty:
            st.success("Student Found!")
            st.dataframe(result, use_container_width=True)
        else:
            st.error("Student not found.")

# UPDATE STUDENT
elif page == "Update Student":

    st.header("✏️ Update Student Details")

    sid = st.text_input("Enter Student ID")

    if st.button("Find Student"):

        result = df[
            df["Student ID"].astype(str) == sid
        ]

        if not result.empty:
            st.session_state.edit_student = sid
            st.success("Student record found!")
        else:
            st.error("Student not found.")

    if st.session_state.get("edit_student"):

        sid = st.session_state.edit_student
        idx = st.session_state.students.index[
            st.session_state.students["Student ID"].astype(str) == sid
        ][0]

        current = st.session_state.students.loc[idx]

        new_name = st.text_input(
            "Full Name",
            value=str(current["Full Name"]),
            key="edit_name"
        )

        new_email = st.text_input(
            "Email",
            value=str(current["Email"]),
            key="edit_email"
        )

        new_mobile = st.text_input(
            "Mobile",
            value=str(current["Mobile"]),
            key="edit_mobile"
        )

        if st.button("Save Changes"):

            if not new_name.strip():
                st.error("Name cannot be empty.")
            elif not new_mobile.isdigit() or len(new_mobile) != 10:
                st.error("Enter a valid 10-digit mobile number.")
            elif "@" not in new_email:
                st.error("Enter a valid email address.")
            else:
                st.session_state.students.loc[
                    idx, "Full Name"
                ] = new_name

                st.session_state.students.loc[
                    idx, "Email"
                ] = new_email

                st.session_state.students.loc[
                    idx, "Mobile"
                ] = new_mobile

                save_data()

                st.session_state.edit_student = None
                st.success("Student details updated!")
                st.rerun()

# DELETE STUDENT
elif page == "Delete Student":

    st.header("🗑️ Delete Student Record")

    sid = st.text_input("Enter Student ID to Delete")

    confirm = st.checkbox("I confirm that I want to delete this record")

    if st.button("Delete Student"):

        if confirm:
            before = len(st.session_state.students)

            st.session_state.students = (
                st.session_state.students[
                    st.session_state.students["Student ID"].astype(str) != sid
                ]
            )

            after = len(st.session_state.students)

            if before > after:
                save_data()
                st.success("Student deleted successfully!")
                st.rerun()
            else:
                st.error("Student ID not found.")
        else:
            st.warning("Please confirm before deleting.")

st.sidebar.divider()
st.sidebar.success("Student Management System")
st.sidebar.caption("Developed using Python & Streamlit")
