## 2025-04-25 - Persistent Repo List Implementation
**Learning:** Streamlit apps often use file-based JSON persistence for local data. Integrating new tracking features requires updating the data initialization loop and providing a simple management UI. Accessibility is enhanced by adding 'help' tooltips to icon-only buttons.
**Action:** Always check the initialization loop and global path constants when adding new persistent features. Use `st.rerun()` after data modifications to keep the UI in sync. Add tooltips to all functional icons.
