from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Navigate to the Streamlit app
        page.goto("http://localhost:8501")

        # Wait for the app to load
        page.wait_for_selector("input[aria-label='Enter your prompt :']")

        # Enter a prompt
        prompt_input = page.get_by_label("Enter your prompt :")
        prompt_input.fill("A beautiful sunset over the ocean")

        # Click the "Generate Image" button
        generate_button = page.get_by_role("button", name="Generate Image")
        generate_button.click()

        # Wait for the generated image to appear
        # We'll wait for the "Generated Image for..." caption to appear
        expect(page.get_by_text("Generated Image for 'A beautiful sunset over the ocean'")).to_be_visible(timeout=120000)

        # Take a screenshot
        page.screenshot(path="jules-scratch/verification/verification.png")
        print("Screenshot taken successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")
        page.screenshot(path="jules-scratch/verification/error.png")

    finally:
        # Close the browser
        browser.close()

with sync_playwright() as playwright:
    run(playwright)