from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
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
    print("Test Passed: Login, element assertion, and cart validation successful.")
finally:
    driver.quit()

