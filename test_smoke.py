from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from conftest import safe_click, log_step

BASE_URL = "https://automationexercise.com"


def test_home_page_load(driver, wait):
    driver.get(BASE_URL)
    log_step("Open homepage")

    logo = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//img[@alt='Website for automation practice']")
    ))
    assert logo.is_displayed()
    log_step("Homepage loaded successfully")


def test_login_page_navigation(driver, wait):
    driver.get(BASE_URL)

    safe_click(driver, wait, By.XPATH, "//a[@href='/login']")
    log_step("Click Signup/Login")

    heading = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//h2[contains(text(),'Login to your account')]")
    ))
    assert heading.is_displayed()
    log_step("Login page displayed")


def test_products_page_navigation(driver, wait):
    driver.get(BASE_URL)

    safe_click(driver, wait, By.XPATH, "//a[@href='/products']")
    log_step("Click Products")

    heading = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//h2[contains(text(),'All Products')]")
    ))
    assert heading.is_displayed()
    log_step("Products page displayed")


def test_cart_page_navigation(driver, wait):
    driver.get(BASE_URL)

    safe_click(driver, wait, By.XPATH, "//a[@href='/view_cart']")
    log_step("Click Cart")

    cart_text = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//li[contains(text(),'Shopping Cart')]")
    ))
    assert cart_text.is_displayed()
    log_step("Cart page displayed")


def test_contact_us_page(driver, wait):
    driver.get(BASE_URL)

    safe_click(driver, wait, By.XPATH, "//a[@href='/contact_us']")
    log_step("Click Contact Us")

    heading = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//h2[contains(text(),'Get In Touch')]")
    ))
    assert heading.is_displayed()
    log_step("Contact Us page displayed")
