import pytest
import yaml
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.options import Options

# File này hiện đang sử dụng webdriver-manager để chạy Selenium cục bộ với ChromeDriver, nhưng để chạy trên Sauce Labs, chúng ta cần sửa đổi code để sử dụng webdriver.Remote và cấu hình phù hợp với Sauce Labs.
try:
    with open("sauce_labs_config.yml", "r") as config_file:
        config = yaml.safe_load(config_file)
        username = config["sauce"]["username"]
        access_key = config["sauce"]["accessKey"]
        sauce_url = config["sauce"]["endpoint"]
except FileNotFoundError:
    username = "Username"  # Thay bằng Username
    access_key = "Access Key"  # Thay bằng Access Key
    sauce_url = "https://ondemand.us-west-1.saucelabs.com:443/wd/hub"

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.set_capability("browserName", "chrome")
    chrome_options.set_capability("browserVersion", "latest")
    chrome_options.set_capability("platformName", "Windows 10")
    chrome_options.set_capability("sauce:options", {
        "name": "Selenium Python Test",
        "build": "selenium-demo-build",
        "username": username,
        "accessKey": access_key
    })
    driver = webdriver.Remote(
        command_executor=f"https://{username}:{access_key}@{sauce_url.split('https://')[1]}",
        options=chrome_options
    )
    yield driver
    driver.quit()

def test_google_search(driver):
    print("Navigating to Google...")
    driver.get("https://www.google.com")
    wait = WebDriverWait(driver, 10)
    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    print("Performing search...")
    search_box.send_keys("Selenium WebDriver Python")
    search_box.submit()
    wait.until(
        EC.presence_of_element_located((By.ID, "search"))
    )
    print(f"Page title: {driver.title}")
    assert "Selenium" in driver.page_source
    print("Search completed successfully!")

def test_element_interaction(driver):
    print("Navigating to test page...")
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    wait = WebDriverWait(driver, 10)
    text_input = wait.until(
        EC.presence_of_element_located((By.ID, "my-text-id"))
    )
    text_input.send_keys("Hello Selenium!")
    password_input = driver.find_element(By.NAME, "my-password")
    password_input.send_keys("secret123")
    dropdown = Select(driver.find_element(By.NAME, "my-select"))
    dropdown.select_by_visible_text("Two")
    checkbox = driver.find_element(By.ID, "my-check-2")
    if not checkbox.is_selected():
        checkbox.click()
    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()
    wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "alert"))
    )
    print("Form submitted successfully!")
    alert = driver.find_element(By.CLASS_NAME, "alert")
    print(f"Confirmation: {alert.text}")
    assert "Form submitted" in alert.text