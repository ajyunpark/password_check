import streamlit as st

from checks import *

st.set_page_config(page_title="Password Analyzer", layout="centered")

#Header
st.title("Password Analyzer")
st.write("Test how secure your password is!")

#Input
password = st.text_input("Enter a password", type = "password")

if st.button("Check"):
    if not password:
        st.warning("Please enter a password first!")

    #Valid password checks

    elif  check_max(password):
        st.error("❌ Password is too long! Please keep it under 64 characters.")

    elif  check_min(password):
        st.error("❌ Password is too short! Use a longer password.")

    elif  check_space(password):
        st.error("❌ Invalid password! Remove all spaces.")

    else:
        st.subheader("Results")

        # Breach check
        count = pwned_check(password)
        if count == 0:
            st.success("✅ This password has never been compromised!")
        else:
            st.error(f"⚠️ This password has been compromised {count:,} times!")

        # Entropy results
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Pool Entropy", f"{round(pool_calculate(password), 3)} bits")
        with col2:
            st.metric("Shannon Entropy", f"{round(shannon_calculate(password), 3)} bits/char")