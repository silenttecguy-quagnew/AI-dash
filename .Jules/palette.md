# Palette Learnings

## 2025-07-05: Secure HTML Rendering in Streamlit
- **Learning**: Using `st.markdown` with `unsafe_allow_html=True` to render dynamic user content (like repository names) creates a Stored XSS risk.
- **Action**: Always use `html.escape()` from the `html` module to sanitize user-provided strings before including them in HTML templates within `st.markdown`.
