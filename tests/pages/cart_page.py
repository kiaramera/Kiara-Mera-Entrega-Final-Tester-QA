from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_cart_page(self):
        """
        Verifica que el usuario se encuentre en la página del carrito.
        """
        return "cart.html" in self.driver.current_url

    def get_title(self):
        """
        Devuelve el título del carrito.
        """
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_TITLE)
        ).text

    def get_cart_items(self):
        """
        Devuelve todos los productos presentes en el carrito.
        """
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_items_count(self):
        """
        Devuelve la cantidad de productos en el carrito.
        """
        return len(self.get_cart_items())

    def get_first_product_name(self):
        """
        Devuelve el nombre del primer producto agregado.
        """
        producto = self.get_cart_items()[0]

        return producto.find_element(
            By.CLASS_NAME,
            "inventory_item_name"
        ).text

    def remove_backpack(self):
        """
        Elimina Sauce Labs Backpack del carrito.
        """
        self.driver.find_element(
            By.ID,
            "remove-sauce-labs-backpack"
        ).click()

    def remove_bike_light(self):
        """
        Elimina Sauce Labs Bike Light del carrito.
        """
        self.driver.find_element(
            By.ID,
            "remove-sauce-labs-bike-light"
        ).click()

    def remove_fleece_jacket(self):
        """
        Elimina Sauce Labs Fleece Jacket del carrito.
        """
        self.driver.find_element(
            By.ID,
            "remove-sauce-labs-fleece-jacket"
        ).click()

    def click_checkout(self):
        """
        Presiona el botón Checkout.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()

    def continue_shopping(self):
        """
        Regresa al catálogo de productos.
        """
        self.driver.find_element(
            *self.CONTINUE_SHOPPING_BUTTON
        ).click()