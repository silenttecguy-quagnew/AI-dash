# 2026-07-04 - Repo Completion List Micro-UX

- **Learning**: Streamlit components rendered with `unsafe_allow_html=True` can sometimes cause issues with standard Playwright locators if they wrap content in multiple layers. `page.get_by_text(..., exact=True)` proved most reliable.
- **Action**: Added tooltips using the `help` parameter to icon-only buttons (✕) to improve accessibility and discoverability in the new Repo Completion List.
