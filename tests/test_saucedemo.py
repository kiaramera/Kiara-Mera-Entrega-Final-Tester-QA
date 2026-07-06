from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login(driver):
    login(driver , "standard_user", "secret_sauce")

    assert "https://www.saucedemo.com/inventory.html" in driver.current_url

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

def test_catalogo_productos(driver):
    login(driver , "standard_user", "secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"


    productos = driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")
    assert len(productos) > 0

    nombre = productos[0].find_element(By.CLASS_NAME,"inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"

def test_agregar_al_carrito(driver):
    login(driver , "standard_user", "secret_sauce")
    wait = WebDriverWait(driver , 10)
    btn_add = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'add to cart')]"))
    )
    btn_add.click()

    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text


    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge") 
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    producto_carrito = driver.find_element(By.CLASS_NAME,"inventory_item_name").text
    assert producto_carrito == nombre_producto

    driver.find_element(By.ID, "react-burger-menu-btn").click()
    menu = driver.find_element(By.CLASS_NAME, "bm-item menu-item").text





    