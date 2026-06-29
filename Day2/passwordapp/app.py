import streamlit as st
st.title("Password Analyser")

password=st.text_input("Enter password type",type="password")

#st.button("Validate")
if st.button("Validate"):
    upper=lower=digit=special=False

    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True

    if len(password)>=8 and upper and lower and digit and special:
        st.success("Strong password, Thank you")
    else:
        st.error("Invalid password")

    if len(password)<8:
        st.write("Must contain 8 characters")
    if not upper:
        st.write("Must contain uppercase")
    if not lower:
        st.write("Must contain lowerrcase")
    if not digit:
        st.write("Must contain digit")
    if not special:
        st.write("Must contain special")