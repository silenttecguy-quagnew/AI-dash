import time
from playwright.sync_api import sync_playwright

def test_repos():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1280, 'height': 1200})
        page = context.new_page()

        # Go to app
        page.goto("http://localhost:8501")

        # Login
        page.fill("input[type='password']", "258088")
        page.click("button:has-text('⚡ ACCESS DASHBOARD')")

        # Wait for dashboard
        page.wait_for_selector("text=Daily Command Centre")

        # Verify initial repos
        assert page.get_by_text("origami.au").is_visible()
        assert page.get_by_text("onafterwards").is_visible()

        # Add a new repo
        page.fill("input[placeholder='repo-name.au']", "new-repo.au")
        page.click("button:has-text('+ Add Repo')")

        # Wait for rerun and verify
        time.sleep(2)
        assert page.get_by_text("new-repo.au").is_visible()

        # Delete the new repo
        # Use the specific delete button for new-repo.au
        page.get_by_role("button", name="✕").nth(2).click() # 0: origami, 1: onafterwards, 2: new-repo (or ✕ in chat/settings but those are in different tabs)

        # Wait for rerun and verify removal
        time.sleep(2)
        assert not page.get_by_text("new-repo.au").is_visible(timeout=5000)

        # Final screenshot
        page.screenshot(path="verification/repos_verified.png")

        browser.close()

if __name__ == "__main__":
    test_repos()
