## 2026-05-13 - Implement Repo Completion List
**Learning:** Initializing data files automatically in Streamlit ensures a smooth first-run experience, but it's important to keep constants like `PRODUCTS_FILE` defined to avoid `NameError` in different parts of the app. Using `html.escape()` is essential for safe rendering of user-supplied data in markdown.
**Action:** Always verify that all referenced constants are defined, especially when refactoring to use short aliases. Use Playwright's `scroll_into_view_if_needed()` to capture elements in lower sections of the layout.
