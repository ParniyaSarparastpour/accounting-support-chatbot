import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="edge",
        choices=["edge", "chrome"],
        help="Browser used for end-to-end testing.",
    )


@pytest.fixture
def browser(request, base_url):
    browser_name = request.config.getoption("--browser")

    if browser_name == "edge":
        options = webdriver.EdgeOptions()
        driver_class = webdriver.Edge
    else:
        options = webdriver.ChromeOptions()
        driver_class = webdriver.Chrome

    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,950")

    driver = driver_class(options=options)

    try:
        driver.get(base_url)
        yield driver
    finally:
        driver.quit()
