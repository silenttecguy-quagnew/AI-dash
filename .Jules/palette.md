## 2026-04-28 - [Repo Completion List Integration]
**Learning:** For maintaining security in a Streamlit app, always use `html.escape()` when rendering user-supplied strings within `st.markdown(unsafe_allow_html=True)`.
**Action:** Consistently use `html.escape()` or `st.text()` for any dynamic user data displayed in the UI.
