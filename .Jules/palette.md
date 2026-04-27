## 2025-05-22 - [Repo Completion List XSS & Accessibility]
**Learning:** User-supplied strings in Streamlit cards must be escaped to prevent XSS when using `unsafe_allow_html=True`. Icon-only buttons need `help` tooltips for better accessibility.
**Action:** Use `html.escape()` for user data in HTML templates and always provide `help` parameters for icon buttons.
