# QA Automation Framework – SauceDemo

## Descripción

Framework de automatización QA desarrollado en **Python**, utilizando **Selenium WebDriver**, **Pytest** y **Requests**.

El proyecto automatiza pruebas funcionales sobre la aplicación SauceDemo e incorpora buenas prácticas utilizadas en proyectos reales de automatización, como el patrón **Page Object Model (POM)**, parametrización de datos, captura automática de evidencias, generación de reportes HTML y pruebas de API.

---

# Objetivos

Este proyecto tiene como objetivo demostrar conocimientos en:

- Automatización de pruebas UI
- Automatización de pruebas API
- Diseño de un framework escalable
- Implementación del patrón Page Object Model (POM)
- Parametrización de pruebas mediante archivos JSON
- Generación de reportes HTML
- Captura automática de screenshots en pruebas fallidas
- Uso de Logging para seguimiento de ejecución

---

# Tecnologías utilizadas

- Python 3.12+
- Selenium WebDriver
- Pytest
- Pytest HTML
- Requests
- WebDriver Manager
- ChromeDriver
- Visual Studio Code

---

# Estructura del proyecto

```text
PRELABAUTO/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── menu_page.py
│
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_catalogo.py
│   │   ├── test_carrito.py
│   │   ├── test_checkout.py
│   │   └── test_logout.py
│   │
│   ├── api/
│   │   └── test_reqres.py
│   │
│   └── data/
│       ├── users.json
│       └── checkout.json
│
├── utils/
│   ├── json_reader.py
│   └── logger.py
│
├── reports/
│
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Casos de prueba automatizados

## Login

- Login exitoso
- Login inválido
- Validación del mensaje de error

## Catálogo

- Validación de carga del catálogo
- Verificación del título
- Verificación de productos disponibles

## Carrito

- Agregar producto al carrito
- Validar badge del carrito
- Verificar producto agregado

## Checkout

- Completar formulario
- Finalizar compra
- Validar mensaje de compra exitosa

## Logout

- Cerrar sesión
- Validar retorno al Login

## API Testing

- GET
- POST
- DELETE
- Validación de códigos HTTP
- Validación del contenido JSON

---

# Instalación

## Clonar el repositorio

```bash
git clone https://github.com/kiaramera/Kiara-Mera-Entregafinal.git
```

Entrar al proyecto

```bash
cd Kiara-Mera-PreEntrega
```

---

## Crear entorno virtual

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar todas las pruebas

```bash
pytest
```

---

# Ejecutar pruebas UI

```bash
pytest tests/ui
```

---

# Ejecutar pruebas API

```bash
pytest tests/api
```

---

# Ejecutar un test específico

```bash
pytest tests/ui/test_login.py
```

---

# Ejecutar utilizando Markers

```bash
pytest -m login
```

```bash
pytest -m carrito
```

```bash
pytest -m checkout
```

```bash
pytest -m api
```

---

# Generar reporte HTML

```bash
pytest --html=reports/reporte.html --self-contained-html
```

El reporte quedará disponible en:

```text
reports/

    reporte.html
```

---

# Captura automática de errores

Cuando una prueba falla, el framework captura automáticamente una imagen del navegador.

Las evidencias se almacenan en:

```text
screenshots/
```

Ejemplo:

```text
screenshots/

test_checkout_20260704_194512.png
```

---

# Parametrización

Las credenciales y datos utilizados durante las pruebas se encuentran en archivos JSON.

Usuarios:

```text
tests/data/users.json
```

Datos del Checkout:

```text
tests/data/checkout.json
```

---

# Logging

Toda la ejecución del framework queda registrada automáticamente en:

```text
reports/execution.log
```

Ejemplo:

```text
INFO  Login iniciado

INFO  Producto agregado

INFO  Checkout completado

INFO  Compra exitosa
```

---

# Buenas prácticas implementadas

- Patrón Page Object Model (POM)
- Separación de responsabilidades
- Código reutilizable
- Parametrización mediante JSON
- Fixtures de Pytest
- Esperas explícitas
- Selectores estables
- Logging
- Captura automática de screenshots
- Reportes HTML
- Framework preparado para escalar

---

# Dependencias

```text
selenium
pytest
pytest-html
webdriver-manager
requests
```

---

# Autor

**Kiara Mera Sandoval**

Proyecto desarrollado como práctica de Automatización QA utilizando Python, Selenium y Pytest.
