import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# Adjust your Flask app URL if different
APP_URL = "http://127.0.0.1:5000/"

@pytest.fixture
def setup_teardown():
    """Setup Chrome browser and teardown after tests."""
    service = Service()  # assumes chromedriver is in PATH
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_valid_input(setup_teardown):
    """Test form submission with valid username and password."""
    driver = setup_teardown
    driver.get(APP_URL)

    driver.find_element(By.NAME, "username").send_keys("Chandrakala")
    driver.find_element(By.NAME, "pwd").send_keys("secure123")
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    try:
        element = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.TAG_NAME, "h2"))
        )
        assert "Hello, Chandrakala" in element.text
    except TimeoutException:
        pytest.fail("Greeting page did not load correctly.")


def test_empty_username(setup_teardown):
    """Test submission with empty username."""
    driver = setup_teardown
    driver.get(APP_URL)

    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "pwd").send_keys("pass123")
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    # Wait and check for error message
    try:
        element = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//p[@style='color:red;']"))
        )
        assert "Both fields are required" in element.text
    except TimeoutException:
        pytest.fail("Error message not displayed for empty username.")


def test_empty_password(setup_teardown):
    """Test submission with empty password."""
    driver = setup_teardown
    driver.get(APP_URL)

    driver.find_element(By.NAME, "username").send_keys("Kolluri")
    driver.find_element(By.NAME, "pwd").clear()
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    try:
        element = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//p[@style='color:red;']"))
        )
        assert "Both fields are required" in element.text
    except TimeoutException:
        pytest.fail("Error message not displayed for empty password.")
