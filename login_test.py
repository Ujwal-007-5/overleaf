from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
import random

def slow_type(element, text):
    """Simulates typing character by character with random delays."""
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(0.1, 0.3))

options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
# Adding a common user agent to appear more like a regular browser
options.add_argument('user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.50 Safari/537.36')
driver = webdriver.Chrome(options=options)

driver.get("https://extrape.com/login")

wait = WebDriverWait(driver, 20)
long_wait = WebDriverWait(driver, 60) # A longer wait for pages that might take time to load

try:
    print("Attempting to log in with Google...")
    main_window_handle = driver.current_window_handle
    print(f"Main window handle: {main_window_handle}")

    # The button is being intercepted by another element, so we use a JavaScript click.
    google_login_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(., 'Continue via Google')]")))
    driver.execute_script("arguments[0].click();", google_login_btn)

    print("Clicked 'Continue via Google'. Waiting for new window...")

    # Wait for the new window to open
    wait.until(EC.number_of_windows_to_be(2))

    # Get all window handles
    all_window_handles = driver.window_handles
    new_window_handle = [handle for handle in all_window_handles if handle != main_window_handle][0]

    # Switch to the new window
    driver.switch_to.window(new_window_handle)
    print("Switched to new window.")

    # --- Start of Google Login Automation ---

    # Enter email
    print("Entering email address slowly...")
    email_input = long_wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email' and @name='identifier']")))
    slow_type(email_input, "ujwalldangi@gmail.com")

    # Click Next
    print("Clicking 'Next' after email...")
    time.sleep(random.uniform(0.5, 1.0))
    next_btn = long_wait.until(EC.element_to_be_clickable((By.XPATH, "//*[text()='Next']")))
    next_btn.click()

    # Enter password
    print("Entering password slowly...")
    try:
        password_input = long_wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password' and @name='Passwd']")))
        slow_type(password_input, "spacebar3530")
    except TimeoutException:
        print("❌ Could not find password input field. Dumping page source for debugging.")
        print(driver.page_source)
        raise

    # Click Next
    print("Clicking 'Next' after password...")
    time.sleep(random.uniform(0.5, 1.0))
    password_next_btn = long_wait.until(EC.element_to_be_clickable((By.XPATH, "//*[text()='Next']")))
    password_next_btn.click()

    # --- End of Google Login Automation ---

    # After login, switch back to the main window
    print("Login submitted. Switching back to main window...")
    driver.switch_to.window(main_window_handle)

    # Wait for the main window to reflect the login state
    long_wait.until_not(EC.url_contains('/login'))
    print(f"URL of main window after login: {driver.current_url}")
    print("🎉 Login appears to be successful!")


except Exception as e:
    print(f"❌ Error Type: {type(e).__name__}")
    print(f"❌ Error: {e}")
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    # Try to save screenshot from the current window
    try:
        driver.save_screenshot(f"extrape_error_{timestamp}.png")
        print(f"📷 Screenshot saved as extrape_error_{timestamp}.png")
    except Exception as screenshot_error:
        print(f"Could not save screenshot: {screenshot_error}")


finally:
    print("Script finished. Quitting driver.")
    driver.quit()
