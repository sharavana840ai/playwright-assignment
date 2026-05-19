from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Launch browser
    browser = p.chromium.launch(headless=False)

    # Create page
    page = browser.new_page()

    # Open website
    page.goto("https://demoqa.com/login")

    # Enter username
    page.fill("#userName", "testuser")

    # Enter password
    page.fill("#password", "Test@123")

    # Click login button
    page.click("#login")

    # Wait for 5 seconds
    page.wait_for_timeout(5000)

    # Save screenshot
    page.screenshot(path="login.png")

    print("Playwright test executed successfully")

    # Close browser
    browser.close()