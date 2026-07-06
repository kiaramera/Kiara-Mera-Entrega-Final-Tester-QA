import pytest

from pages.login_page import LoginPage
from utils.json_reader import JsonReader
from utils.logger import Logger


logger = Logger.get_logger()

# Carga todos los usuarios desde el JSON
users = JsonReader.read_json("tests/data/users.json")


@pytest.mark.login
@pytest.mark.parametrize("user", users)
def test_login(driver, user):
    """
    Verifica que los usuarios válidos puedan iniciar sesión.
    """

    logger.info("===== TEST LOGIN =====")

    login_page = LoginPage(driver)

    logger.info("Abriendo SauceDemo")
    login_page.open()

    logger.info(f"Intentando login con: {user['username']}")

    login_page.login(
        user["username"],
        user["password"]
    )

    assert login_page.is_logged_in(), \
        f"No fue posible iniciar sesión con {user['username']}"

    logger.info("Login exitoso")