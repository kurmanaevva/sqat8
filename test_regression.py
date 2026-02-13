from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from conftest import safe_click, log_step

BASE_URL = "https://automationexercise.com"


def test_valid_login(driver, wait):
    driver.get(BASE_URL)
    safe_click(driver, wait, By.XPATH, "//a[@href='/login']")
    log_step("Navigate to login page")

    wait.until(EC.visibility_of_element_located((By.NAME, "email"))).send_keys("kurmanaeva27@gmail.com")
    log_step("Enter email")

    driver.find_element(By.NAME, "password").send_keys("1234")
    log_step("Enter password")

    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    log_step("Submit login form")

    wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Logout')]")))
    assert "login" not in driver.current_url
    log_step("Login successful")


def test_search_product(driver, wait):
    driver.get(BASE_URL + "/products")
    wait.until(EC.visibility_of_element_located((By.ID, "search_product"))).send_keys("Blue Top")
    log_step("Enter product to search: Blue Top")

    driver.find_element(By.ID, "submit_search").click()
    log_step("Click Search")

    result = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Searched Products')]")))
    assert result.is_displayed()
    log_step("Search results displayed")


def test_view_product_details(driver, wait):
    driver.get(BASE_URL + "/products")
    product = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[contains(@href,'product_details')])[1]")))

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product)
    driver.execute_script("arguments[0].click();", product)
    log_step("Click first product to view details")

    detail = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='product-information']")))
    assert detail.is_displayed()
    log_step("Product details displayed")


def test_add_to_cart(driver, wait):
    driver.get(BASE_URL + "/products")
    add_btn = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[contains(@class,'add-to-cart')])[1]")))

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_btn)
    driver.execute_script("arguments[0].click();", add_btn)
    log_step("Click Add to Cart")

    added = wait.until(EC.visibility_of_element_located((By.XPATH, "//h4[contains(text(),'Added!')]")))
    assert added.is_displayed()
    log_step("Product added to cart")


def test_logout(driver, wait):
    driver.get(BASE_URL)
    safe_click(driver, wait, By.XPATH, "//a[@href='/login']")
    log_step("Navigate to login page")

    wait.until(EC.visibility_of_element_located((By.NAME, "email"))).send_keys("kurmanaeva27@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("1234")
    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    log_step("Login to prepare for logout")

    safe_click(driver, wait, By.XPATH, "//a[contains(text(),'Logout')]")
    log_step("Click Logout")

    heading = wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Login to your account')]")))
    assert heading.is_displayed()
    log_step("Logout successful")
