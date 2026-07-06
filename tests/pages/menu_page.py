from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MenuPage:

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    MENU_PANEL = (By.CLASS_NAME, "bm-menu-wrap")

    ALL_ITEMS = (By.ID, "inventory_sidebar_link")
    ABOUT = (By.ID, "about_sidebar_link")
    LOGOUT = (By.ID, "logout_sidebar_link")
    RESET_APP_STATE = (By.ID, "reset_sidebar_link")
    CLOSE_MENU = (By.ID, "react-burger-cross-btn")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_menu(self):
        """
        Abre el menú lateral.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.MENU_BUTTON)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.LOGOUT)
        )

    def close_menu(self):
        """
        Cierra el menú lateral.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.CLOSE_MENU)
        ).click()

    def is_menu_open(self):
        """
        Verifica si el menú está abierto.
        """
        return self.driver.find_element(
            *self.MENU_PANEL
        ).is_displayed()

    def click_all_items(self):
        """
        Regresa al catálogo de productos.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.ALL_ITEMS)
        ).click()

    def click_about(self):
        """
        Abre la página About.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.ABOUT)
        ).click()

    def logout(self):
        """
        Cierra la sesión del usuario.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT)
        ).click()

    def reset_app_state(self):
        """
        Reinicia el estado de la aplicación.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.RESET_APP_STATE)
        ).click()

    def is_logged_out(self):
        """
        Verifica que el usuario haya vuelto a la pantalla de login.
        """
        return "saucedemo.com" in self.driver.current_url \
            and "inventory" not in self.driver.current_url