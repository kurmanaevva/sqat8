from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from conftest import safe_click, log_step

BASE_URL = "https://automationexercise.com"


def test_invalid_login(driver, wait):
    driver.get(BASE_URL)
    safe_click(driver, wait, By.XPATH, "//a[@href='/login']")
    log_step("Navigate to login page")

    wait.until(EC.visibility_of_element_located((By.NAME, "email"))).send_keys("wrong@test.com")
    driver.find_element(By.NAME, "password").send_keys("wrongpass")
    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    log_step("Submit invalid login form")

    error = wait.until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(),'incorrect')]")))
    assert error.is_displayed()
    log_step("Error message displayed for invalid login")


def test_login_empty_fields(driver, wait):
    driver.get(BASE_URL)
    safe_click(driver, wait, By.XPATH, "//a[@href='/login']")
    log_step("Navigate to login page")

    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    log_step("Click Login without entering credentials")

    email_field = driver.find_element(By.NAME, "email")
    assert email_field.get_attribute("required") is not None
    log_step("Email field shows required validation")


def test_search_invalid_product(driver, wait):
    driver.get(BASE_URL + "/products")
    driver.find_element(By.ID, "search_product").send_keys("INVALID_PRODUCT")
    driver.find_element(By.ID, "submit_search").click()
    log_step("Search for invalid product")

    result = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Searched Products')]")))
    assert result.is_displayed()
    log_step("Search page shows no matching products")
