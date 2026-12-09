from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.saucedemo.com"


def login(driver, username, password):
    wait = WebDriverWait(driver, 10)
    driver.get(URL)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_successful_login(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    assert title == "Products"


def test_failed_login_shows_error(driver):
    login(driver, "standard_user", "wrong_password")
    wait = WebDriverWait(driver, 10)
    error = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    ).text
    assert "Username and password do not match" in error


def test_add_to_cart(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
    assert badge == "1"