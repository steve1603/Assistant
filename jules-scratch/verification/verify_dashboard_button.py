from playwright.sync_api import sync_playwright, expect

def main():
    with sync_playwright() as p:
        electron_app = p._electron.launch(args=['.'])

        # Get the first window that opens
        page = electron_app.first_window()

        # Click the analytics button
        page.click('#analytics-button')

        # Take a screenshot
        page.screenshot(path="jules-scratch/verification/verification.png")

        electron_app.close()

main()