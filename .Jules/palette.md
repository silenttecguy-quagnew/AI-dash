## 2025-05-15 - Streamlit Accessibility and Security
**Learning:** Icon-only buttons in Streamlit need the `help` parameter to provide tooltips for screen readers and general UX. User input rendered with `unsafe_allow_html=True` must be escaped with `html.escape()` to prevent XSS.
**Action:** Always include `help` for icon buttons and use `html.escape()` for any user-controlled strings in markdown components.
