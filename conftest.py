import pytest
from utils.helpers import get_driver

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

@pytest.mark.login
@pytest.mark.smoke
def test_login():
    pass


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest

@pytest.fixture
chrome_options.add_argument("--incognito")


import os
from datetime import datetime

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.logger import Logger


logger = Logger.get_logger()


@pytest.fixture(scope="function")
def driver():

    logger.info("========== INICIO DEL TEST ==========")

    options = webdriver.ChromeOptions()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-popup-blocking")

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    driver.implicitly_wait(5)

    yield driver

    logger.info("Cerrando navegador")

    driver.quit()

    logger.info("========== FIN DEL TEST ==========\n")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            os.makedirs("screenshots", exist_ok=True)

            fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            nombre = f"{item.name}_{fecha}.png"

            ruta = os.path.join(
                "screenshots",
                nombre
            )

            driver.save_screenshot(ruta)

            logger.error(
                f"Test FALLÓ. Screenshot guardado en: {ruta}"
            )