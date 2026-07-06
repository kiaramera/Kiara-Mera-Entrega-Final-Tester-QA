from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self):
        """
        Devuelve el título de la página.
        """
        return self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        ).text

    def is_inventory_page(self):
        """
        Verifica que el usuario se encuentre en el catálogo.
        """
        return "inventory.html" in self.driver.current_url

    def get_products(self):
        """
        Devuelve la lista de productos mostrados.
        """
        return self.driver.find_elements(*self.PRODUCTS)

    def get_products_count(self):
        """
        Devuelve la cantidad de productos.
        """
        return len(self.get_products())

    def get_first_product_name(self):
        """
        Devuelve el nombre del primer producto.
        """
        producto = self.get_products()[0]

        return producto.find_element(
            By.CLASS_NAME,
            "inventory_item_name"
        ).text

    def add_backpack_to_cart(self):
        """
        Agrega Sauce Labs Backpack al carrito.
        """
        boton = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        )

        boton.click()

    def add_bike_light_to_cart(self):
        """
        Agrega Sauce Labs Bike Light.
        """
        boton = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-bike-light")
            )
        )

        boton.click()

    def add_fleece_jacket_to_cart(self):
        """
        Agrega Sauce Labs Fleece Jacket.
        """
        boton = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-fleece-jacket")
            )
        )

        boton.click()

    def get_cart_badge(self):
        """
        Devuelve el número de productos en el carrito.
        """
        return self.wait.until(
            EC.visibility_of_element_located(
                self.CART_BADGE
            )
        ).text

    def open_cart(self):
        """
        Abre el carrito.
        """
        self.driver.find_element(
            *self.CART_LINK
        ).click()