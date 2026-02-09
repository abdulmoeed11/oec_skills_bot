import time
import sys
import winsound
from playwright.sync_api import sync_playwright

def alert_user(message):
    print(f"\n[ALERT] {message}")
    # Play a sound on Windows
    try:
        winsound.Beep(1000, 500)  # Frequency 1000Hz, Duration 500ms
        time.sleep(0.5)
        winsound.Beep(1000, 500)
    except:
        pass  # Ignore if sound fails (e.g. not Windows or no speakers)

def run_bot():
    print("Welcome to the OEC Course Automation Bot")
    
    if len(sys.argv) == 3:
        cnic = sys.argv[1]
        password = sys.argv[2]
        print(f"Using CNIC: {cnic} from command line.")
    else:
        cnic = input("Enter your CNIC (with dashes like 12345-1234567-1): ").strip()
        password = input("Enter your Password: ").strip()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("\nNavigating to login page...")
        page.goto("https://softskills.oec.gov.pk/portal/soft-skill")

        # Attempt to fill login form
        try:
            print("Attempting to fill login credentials...")
            
            # These are guesses based on common patterns. If they fail, user will log in manually.
            # Try to find CNIC input
            cnic_input = page.get_by_placeholder("CNIC", exact=False).or_(page.locator("input[name='cnic']")).or_(page.locator("input[id*='cnic']"))
            if cnic_input.count() > 0:
                cnic_input.first.fill(cnic)
            else:
                print("Could not automatically find CNIC field. Please fill it manually.")

            # Try to find Password input
            password_input = page.locator("input[type='password']")
            if password_input.count() > 0:
                password_input.first.fill(password)
            else:
                print("Could not automatically find Password field. Please fill it manually.")

            # Try to click login/submit
            submit_btn = page.locator("button[type='submit']").or_(page.get_by_role("button", name="Login")).or_(page.get_by_role("button", name="Sign In"))
            if submit_btn.count() > 0:
                submit_btn.first.click()
            else:
                print("Could not automatically find Login button. Please click it manually.")
                
        except Exception as e:
            print(f"Error during auto-login attempt: {e}")
            print("Please log in manually.")

        print("\n--- MANUAL ACTION REQUIRED IF NOT LOGGED IN ---")
        print("Please ensure you are logged in and on the course dashboard/player page.")
        input("Press Enter here once you are ready to start the automation loop...")

        print("\nStarting automation loop based on 'Next' button clicks every 15 seconds...")
        
        while True:
            try:
                # Check for unexpected alerts or errors (basic check)
                if page.locator("text=Error").is_visible() or page.locator("text=Unexpected").is_visible():
                    alert_user("Unexpected error message found on page!")
                    action = input("Type 'c' to continue, 'q' to quit: ")
                    if action.lower() == 'q':
                        break

                # Check for "Next" button first
                # Look for a button with text "Next" or an arrow icon if text is hidden
                # Adjust selector based on actual page structure if needed
                next_button = page.get_by_role("button", name="Next", exact=True).or_(page.locator("button:has-text('Next')"))
                
                if next_button.is_visible():
                    print("Found 'Next' button. Clicking...")
                    next_button.click()
                else:
                    # If Next not found, check for Mark as Completed
                    # Using broad matching for text, assuming it might be a button or link
                    mark_completed = page.get_by_text("Mark as Complete", exact=False)
                    if mark_completed.is_visible():
                        print("Found 'Mark as completed' button. Clicking...")
                        mark_completed.click()
                    else:
                        # Neither found
                        print("Neither 'Next' nor 'Mark as completed' found.")
                        alert_user("Manual intervention required: No known buttons found.")

                # Wait 15 seconds
                for i in range(15, 0, -1):
                    print(f"Waiting {i}s...", end="\r")
                    time.sleep(1)
                print(" " * 20, end="\r") # Clear line

            except KeyboardInterrupt:
                print("\nStopping bot...")
                break
            except Exception as e:
                print(f"\nError in loop: {e}")
                time.sleep(5)

        browser.close()

if __name__ == "__main__":
    run_bot()
