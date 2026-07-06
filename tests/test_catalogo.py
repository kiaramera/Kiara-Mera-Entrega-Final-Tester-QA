import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.json_reader import JsonReader
from utils.logger import Logger


logger = Logger.get_logger()

user = JsonReader.get_user()


@pytest.mark.catalogo
def test_catalogo_productos(driver):
    """
    Verifica que el catálogo cargue correctamente y que existan productos.
    """

    logger.info("========== TEST CATÁLOGO ==========")

    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    logger.info("Abriendo SauceDemo")
    login.open()

    logger.info("Iniciando sesión")
    login.login(
        user["username"],
        user["password"]
    )

    logger.info("Validando acceso al catálogo")

    assert inventory.is_inventory_page()

    logger.info("Verificando título")

    assert inventory.get_title() == "Products"

    logger.info("Verificando cantidad de productos")

    cantidad = inventory.get_products_count()

    assert cantidad > 0

    logger.info(f"Productos encontrados: {cantidad}")

    logger.info("Verificando primer producto")

    primer_producto = inventory.get_first_product_name()

    assert primer_producto == "Sauce Labs Backpack"

    logger.info("Catálogo validado correctamente")