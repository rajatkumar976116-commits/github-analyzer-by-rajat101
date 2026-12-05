import streamlit as st
from github_api import get_pr_details
from ai_analyzer import analyze_code

st.set_page_config(page_title="GitHub PR Bug Finder", page_icon="🔍")
st.title("🔍 GitHub PR Code Explainer & Bug Finder")

pr_url = st.text_input("Enter GitHub Pull Request URL:", placeholder="https://github.com/owner/repo/pull/1")

if st.button("Analyze PR"):
    if not pr_url:
        st.warning("Please enter a GitHub PR URL.")
    else:
        with st.spinner("Fetching PR details from GitHub..."):
            files, error = get_pr_details(pr_url)

        if error:
            st.error(error)
        else:
            st.success(f"Fetched {len(files)} changed file(s).")
            
            with st.expander("View Changed Files"):
                for f in files:
                    st.write(f"**{f['filename']}**")

            with st.spinner("Analyzing code with AI..."):
                analysis = analyze_code(files)

            st.subheader("🤖 AI Code Analysis & Bug Report")
            st.markdown(analysis)