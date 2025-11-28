from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import sys
import os
import time

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

class HIESBot:
    def __init__(self, headless=True):
        self.options = Options()
        if headless:
            self.options.add_argument("--headless=new")
        self.options.add_argument("--no-sandbox")
        self.options.add_argument("--disable-dev-shm-usage")
        self.options.add_argument("--window-size=1920,1080")
        self.driver = None

    def start_driver(self):
        print("Starting Chrome Driver...")
        self.driver = webdriver.Chrome(options=self.options)

    def login(self):
        if not self.driver:
            self.start_driver()

        print(f"Navigating to {config.HIES_URL}...")
        self.driver.get(config.HIES_URL)

        try:
            print("Entering credentials...")
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#user_login"))
            ).send_keys(config.HIES_USERNAME)

            self.driver.find_element(By.CSS_SELECTOR, "#user_pass").send_keys(config.HIES_PASSWORD)
            
            print("Clicking Login...")
            self.driver.find_element(By.CSS_SELECTOR, "#wp-submit").click()

            # Wait for navigation (check for title or a dashboard element)
            # For now, we'll wait a few seconds and print the title
            time.sleep(5)
            print(f"Login attempt complete. Current Page Title: {self.driver.title}")
            print(f"Current URL: {self.driver.current_url}")
            
            return True

        except Exception as e:
            print(f"Error during login: {e}")
            return False

    def search_customer(self, customer_name):
        """
        Navigates to the search page, searches for the customer, and scrapes the Insurance Number.
        """
        if not self.driver:
            self.login()

        try:
            print(f"Searching for customer: {customer_name}...")
            
            # 1. Click Online Job Registration
            # Selector: .header-button > a:nth-child(1) > span:nth-child(1)
            print("Clicking 'Online Job Registration'...")
            original_window = self.driver.current_window_handle
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".header-button > a:nth-child(1) > span:nth-child(1)"))
            ).click()
            
            # Switch to new tab
            print("Switching to new tab...")
            WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
            for window_handle in self.driver.window_handles:
                if window_handle != original_window:
                    self.driver.switch_to.window(window_handle)
                    break
            
            print(f"Switched to tab: {self.driver.title}")

            # 1.5 Click 'Last Month' filter (Required before search)
            # Selector: .dnnRadiobutton-checked > span:nth-child(1) > img:nth-child(1)
            # Note: The selector provided implies it's already checked, but we might need to find the unchecked one or the label.
            # Let's try clicking the label "Last Month" to be safe, or the specific radio button.
            print("Clicking 'Last Month' filter...")
            try:
                # Try finding by label text first as it's more robust
                self.driver.find_element(By.XPATH, "//label[contains(text(), 'Last Month')]").click()
            except:
                # Fallback to the user's selector or a generic radio button input
                print("Could not click by label, trying generic selector...")
                # Assuming the radio button for 'Last Month' is the first one
                radios = self.driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
                if radios:
                    radios[0].click()
            
            time.sleep(2) # Wait for filter to apply

            # 2. Input name on search bar
            print("Entering search term...")
            # Try to find the input by a partial ID or just by tag if the ID is dynamic
            try:
                # Increased wait to 30s as per user feedback
                search_box = WebDriverWait(self.driver, 30).until(
                    EC.visibility_of_element_located((By.CSS_SELECTOR, "input[id*='txtSearch']"))
                )
                print(f"Found search box with ID: {search_box.get_attribute('id')}")
                search_box.click() # Ensure focus
                search_box.clear()
                search_box.send_keys(customer_name)
                print("Waiting for input to register...")
                time.sleep(3) # Wait for input to register
            except Exception as e:
                print(f"Could not find search box by partial ID: {e}")
                # Fallback: Print all inputs to debug
                inputs = self.driver.find_elements(By.TAG_NAME, "input")
                print(f"Found {len(inputs)} inputs on page:")
                for i in inputs:
                    print(f" - ID: {i.get_attribute('id')}, Name: {i.get_attribute('name')}, Type: {i.get_attribute('type')}")
                raise e
            
            # 3. Press search button
            # Selector: #dnn_ctr431_Installation_btnSearch
            print("Clicking Search...")
            self.driver.find_element(By.CSS_SELECTOR, "#dnn_ctr431_Installation_btnSearch").click()
            time.sleep(2) # Wait for table to reload
            
            # 4. Press view button on the record that comes up
            # Selector: #dnn_ctr431_Installation_gvResult_linkEdit_0
            # Note: This assumes the first result is the correct one.
            print("Clicking View on first result...")
            WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "#dnn_ctr431_Installation_gvResult_linkEdit_0"))
            ).click()
            
            # 5. Find the insurance number field and copy the value
            # Selector: #dnn_ctr431_InstallationCRUD_txtInsuranceNumber
            print("Scraping Insurance Number...")
            insurance_field = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#dnn_ctr431_InstallationCRUD_txtInsuranceNumber"))
            )
            insurance_number = insurance_field.get_attribute("value")
            
            print(f"Found Insurance Number: {insurance_number}")
            return insurance_number

        except Exception as e:
            print(f"Error searching for customer: {e}")
            # Capture screenshot on error
            self.driver.save_screenshot("hies_error.png")
            print("Saved error screenshot to hies_error.png")
            return None

    def close(self):
        if self.driver:
            self.driver.quit()

if __name__ == "__main__":
    bot = HIESBot(headless=True) # Set headless=False to watch it work
    try:
        if bot.login():
            # Test with the user's example
            insurance_num = bot.search_customer("Marie Rodger")
            
            if insurance_num:
                # Save to DB
                from database import DatabaseManager
                db = DatabaseManager()
                db.save_job("Marie Rodger", {"hies_insurance_number": insurance_num})
    finally:
        bot.close()
