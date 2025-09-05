import pytest
import yaml
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.options import Options

# Đọc thông tin từ lambdatest_config.yml (tùy chọn)
try:
    with open("lambdatest_config.yml", "r") as config_file:
        config = yaml.safe_load(config_file)
        username = config["lambdatest"]["username"]
        access_key = config["lambdatest"]["accessKey"]
        lambdatest_url = config["lambdatest"]["endpoint"]
except FileNotFoundError:
    username = "your_lambdatest_username"  # Thay bằng Username của bạn
    access_key = "your_lambdatest_access_key"  # Thay bằng Access Key của bạn
    lambdatest_url = "hub.lambdatest.com/wd/hub"

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.set_capability("browserName", "Chrome")
    chrome_options.set_capability("browserVersion", "latest")
    chrome_options.set_capability("platformName", "Windows 11")
    chrome_options.set_capability("LT:Options", {
        "name": "Selenium Python Test on LambdaTest",
        "build": "selenium-lambdatest-build",
        "username": username,
        "accessKey": access_key,
        "visual": True,  # Bật screenshot
        "video": True,   # Bật ghi video
        "console": "error",  # Ghi log console
        "network": True  # Ghi log mạng
    })
    driver = webdriver.Remote(
        command_executor=f"https://{username}:{access_key}@{lambdatest_url}",
        options=chrome_options
    )
    yield driver
    # Đánh dấu trạng thái test
    driver.execute_script("lambda-status=passed")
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