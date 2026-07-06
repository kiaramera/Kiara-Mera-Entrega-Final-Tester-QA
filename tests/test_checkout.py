import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.json_reader import JsonReader
from utils.logger import Logger


logger = Logger.get_logger()

user = JsonReader.get_user()

checkout_data = JsonReader.get_checkout_data()


@pytest.mark.checkout
def test_checkout(driver):
    """
    Verifica que un usuario pueda completar
    exitosamente el proceso de compra.
    """

    logger.info("========== TEST CHECKOUT ==========")

    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    # Abrir sitio
    logger.info("Abriendo SauceDemo")
    login.open()

    # Login
    logger.info("Realizando login")

    login.login(
        user["username"],
        user["password"]
    )

    assert inventory.is_inventory_page()

    logger.info("Login exitoso")

    # Agregar producto
    logger.info("Agregando producto")

    inventory.add_backpack_to_cart()

    assert inventory.get_cart_badge() == "1"

    logger.info("Producto agregado correctamente")

    # Abrir carrito
    inventory.open_cart()

    assert cart.is_cart_page()

    logger.info("Carrito abierto")

    # Checkout
    cart.click_checkout()

    assert checkout.is_checkout_step_one()

    logger.info("Checkout iniciado")

    # Completar formulario
    checkout.complete_checkout_information(
        checkout_data["first_name"],
        checkout_data["last_name"],
        checkout_data["postal_code"]
    )

    logger.info("Formulario completado")

    # Continuar
    checkout.continue_checkout()

    logger.info("Resumen del pedido mostrado")

    # Finalizar compra
    checkout.finish_checkout()

    logger.info("Compra finalizada")

    # Validación final
    mensaje = checkout.get_complete_message()

    assert mensaje == "Thank you for your order!"

    logger.info("Compra realizada exitosamente")

    # Volver al catálogo
    checkout.back_home()

    assert inventory.is_inventory_page()

    logger.info("Regresó al catálogo")