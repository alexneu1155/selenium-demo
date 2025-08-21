#!/usr/bin/env python3
"""
Basic Selenium WebDriver example
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time


def setup_driver():
    """Set up Chrome driver with options"""
    chrome_options = Options()
    # Uncomment the line below to run in headless mode
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Automatically download and use the appropriate ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def example_google_search():
    """Example: Perform a Google search"""
    driver = setup_driver()
    
    try:
        # Navigate to Google
        print("Navigating to Google...")
        driver.get("https://www.google.com")
        
        # Wait for the search box to be present
        wait = WebDriverWait(driver, 10)
        search_box = wait.until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        
        # Type search query
        print("Performing search...")
        search_box.send_keys("Selenium WebDriver Python")
        search_box.submit()
        
        # Wait for results to load
        wait.until(
            EC.presence_of_element_located((By.ID, "search"))
        )
        
        # Get page title
        print(f"Page title: {driver.title}")
        
        # Wait a bit to see the results (optional)
        time.sleep(2)
        
        print("Search completed successfully!")
        
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Clean up
        driver.quit()
        print("Browser closed.")


def example_element_interaction():
    """Example: Interact with web elements"""
    driver = setup_driver()
    
    try:
        # Navigate to a test page
        print("Navigating to test page...")
        driver.get("https://www.selenium.dev/selenium/web/web-form.html")
        
        # Find and interact with form elements
        wait = WebDriverWait(driver, 10)
        
        # Text input
        text_input = wait.until(
            EC.presence_of_element_located((By.ID, "my-text-id"))
        )
        text_input.send_keys("Hello Selenium!")
        
        # Password input
        password_input = driver.find_element(By.NAME, "my-password")
        password_input.send_keys("secret123")
        
        # Dropdown select
        from selenium.webdriver.support.select import Select
        dropdown = Select(driver.find_element(By.NAME, "my-select"))
        dropdown.select_by_visible_text("Two")
        
        # Checkbox
        checkbox = driver.find_element(By.ID, "my-check-2")
        if not checkbox.is_selected():
            checkbox.click()
        
        # Submit button
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_button.click()
        
        # Wait for confirmation
        wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "alert"))
        )
        
        print("Form submitted successfully!")
        
        # Get confirmation message
        alert = driver.find_element(By.CLASS_NAME, "alert")
        print(f"Confirmation: {alert.text}")
        
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        driver.quit()
        print("Browser closed.")


if __name__ == "__main__":
    print("Selenium WebDriver Example")
    print("-" * 40)
    
    # Run examples
    print("\n1. Google Search Example:")
    example_google_search()
    
    print("\n2. Element Interaction Example:")
    example_element_interaction()