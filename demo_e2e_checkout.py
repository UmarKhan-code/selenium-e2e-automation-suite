import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    logging.info("Navigating to SauceDemo login page")
    driver.get("https://saucedemo.com")
    driver.maximize_window()

    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title"))).text
    assert title == "Products", f"Expected 'Products', got '{title}'"

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert cart_count == "1", f"Expected cart count '1', got '{cart_count}'"

    driver.save_screenshot("test_passed.png")
    logging.info("Test Passed: Login, element assertion, and cart validation successful.")
except Exception as e:
    driver.save_screenshot("test_failed.png")
    logging.error(f"Test Failed: {e}")
    raise
finally:
    driver.quit()
