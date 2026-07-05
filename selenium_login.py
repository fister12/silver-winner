import random
import string
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService

def generate_random_email():
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"user_{random_str}@example.com"

def generate_random_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def run_selenium_login():
    driver = None
    
    # Try Chrome first
    try:
        print("Attempting to open Chrome...")
        options = webdriver.ChromeOptions()
        # Keep window open to see the action
        driver = webdriver.Chrome(options=options)
    except Exception as e:
        print(f"Chrome failed to start: {e}")
        # Fallback to Edge
        try:
            print("Attempting to open Edge...")
            options = webdriver.EdgeOptions()
            driver = webdriver.Edge(options=options)
        except Exception as e2:
            print(f"Edge failed to start: {e2}")
            raise Exception("Failed to start either Chrome or Edge webdrivers.")

    try:
        # 1. Open the Laravel login page
        print("Navigating to http://localhost/login...")
        driver.get("http://localhost/login")
        time.sleep(2)  # Wait for page load
        
        # 2. Generate random credentials
        email = generate_random_email()
        password = generate_random_password()
        print(f"Generated Random Email: {email}")
        print(f"Generated Random Password: {password}")
        
        # 3. Locate email and password fields
        email_field = driver.find_element(By.ID, "email")
        password_field = driver.find_element(By.ID, "password")
        
        # 4. Fill email and password
        print("Typing credentials...")
        email_field.send_keys(email)
        time.sleep(1)
        password_field.send_keys(password)
        time.sleep(1)
        
        # 5. Click the login button (submit the form)
        print("Submitting the login form...")
        login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        login_button.click()
        
        # 6. Wait for a few seconds to observe the result
        time.sleep(4)
        print("Automation complete. Exiting...")
        
    except Exception as e:
        print(f"An error occurred during automation: {e}")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    run_selenium_login()
