## 2024-06-12 - Repo Completion List Persistence

**Learning:** Persistence in Streamlit apps using JSON files requires careful initialization and error handling for missing files. Short-hand constant names (like PF, RF) can lead to NameErrors if not mapped to descriptive aliases in modular code.

**Action:** Ensure all shorthand constants have descriptive aliases. Implement `html.escape()` for any user-provided content rendered with `unsafe_allow_html=True` to maintain security.
