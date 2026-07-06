import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from utils.json_reader import JsonReader
from utils.logger import Logger


logger = Logger.get_logger()

user = JsonReader.get_user()


@pytest.mark.carrito
def test_agregar_producto_al_carrito(driver):
    """
    Verifica que un producto pueda agregarse correctamente
    al carrito de compras.
    """

    logger.info("========== TEST CARRITO ==========")

    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)

    # Abrir SauceDemo
    logger.info("Abriendo SauceDemo")
    login.open()

    # Login
    logger.info("Realizando login")
    login.login(
        user["username"],
        user["password"]
    )

    assert inventory.is_inventory_page()

    # Obtener nombre del primer producto
    producto = inventory.get_first_product_name()

    logger.info(f"Producto seleccionado: {producto}")

    # Agregar producto
    inventory.add_backpack_to_cart()

    logger.info("Producto agregado al carrito")

    # Validar badge
    assert inventory.get_cart_badge() == "1"

    logger.info("Badge del carrito correcto")

    # Abrir carrito
    inventory.open_cart()

    assert cart.is_cart_page()

    logger.info("Carrito abierto correctamente")

    # Validar cantidad
    assert cart.get_items_count() == 1

    logger.info("Cantidad de productos correcta")

    # Validar producto
    assert cart.get_first_product_name() == producto

    logger.info("Producto validado correctamente")