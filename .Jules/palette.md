## 2025-05-22 - [Implementation of Repo Completion List]
**Learning:** Found that the application missing some constants (like `PRODUCTS_FILE`) that were used in deeper tabs, which could cause NameErrors if those tabs are accessed. Also identified that the data initialization routine creates default files if they are missing.
**Action:** Added `REPOSF` and `PRODUCTS_FILE` constants to `app.py`. Implemented the "Repo Completion List" with persistence in `data/repos.json` and a UI component in the Home tab. Verified the feature visually with Playwright.
