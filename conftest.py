import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import threading

# Thread-local storage for test context
_test_context = threading.local()


# ==============================
# Browser Setup
# ==============================
@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-extensions")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.implicitly_wait(5)

    # Store request in thread-local for logging
    _test_context.request = request

    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 20)


# ==============================
# Safe Click (Bypasses Ads)
# ==============================
def safe_click(driver, wait, by, value):
    element = wait.until(EC.presence_of_element_located((by, value)))
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    driver.execute_script("arguments[0].click();", element)


# ==============================
# Step Logger (Auto HTML log)
# ==============================
def log_step(message):
    """Print step and attach to pytest-html automatically"""
    print(f"STEP: {message} ✅")
    request = getattr(_test_context, "request", None)
    if request:
        if not hasattr(request.node, "user_properties"):
            request.node.user_properties = []
        request.node.user_properties.append(("step", message))


# ==============================
# Screenshot on Failure + HTML attachment
# ==============================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    # --------------------------
    # Capture Screenshot on Failure
    # --------------------------
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            screenshots_dir = "screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{item.name}_{timestamp}.png"
            file_path = os.path.join(screenshots_dir, file_name)

            driver.save_screenshot(file_path)
            print(f"\nScreenshot saved: {file_path}")

            # Attach screenshot to pytest-html
            if "pytest_html" in item.config.pluginmanager.list_name_plugin():
                from pytest_html import extras
                extra = getattr(rep, "extra", [])
                extra.append(extras.image(file_path))
                rep.extra = extra

    # --------------------------
    # Attach execution logs to HTML report
    # --------------------------
    if "pytest_html" in item.config.pluginmanager.list_name_plugin():
        extra = getattr(rep, "extra", [])
        for prop in getattr(item, "user_properties", []):
            if prop[0] == "step":
                try:
                    from pytest_html import extras
                    extra.append(extras.text(f"STEP LOG: {prop[1]}"))
                except Exception:
                    pass
        rep.extra = extra
