# Urban Routes – Automated Testing

## 1. Descripción del proyecto

Este proyecto tiene como objetivo automatizar las pruebas del proceso de solicitud de un taxi en la aplicación web **Urban Routes**.

Mediante Selenium WebDriver y Python, se automatiza el flujo de solicitud de un vehículo, verificando las principales funcionalidades de la aplicación desde la configuración de la ruta hasta la aparición de la información del conductor.

## 2. Funcionalidades automatizadas

Las pruebas cubren las siguientes acciones:

1. Configurar las direcciones de origen y destino.
2. Seleccionar la tarifa Comfort.
3. Introducir el número de teléfono.
4. Obtener e introducir el código de confirmación SMS.
5. Agregar una tarjeta de crédito.
6. Escribir un mensaje para el conductor.
7. Solicitar una manta y pañuelos.
8. Solicitar dos helados.
9. Confirmar la aparición del modal de búsqueda de taxi.
10. Esperar la información del conductor (verificación opcional).

## 3. Tecnologías y herramientas utilizadas

| Tecnología | Descripción |
|---|---|
| Python | Lenguaje de programación utilizado para desarrollar las pruebas. |
| Selenium WebDriver | Automatización de la interacción con el navegador web. |
| Pytest | Framework utilizado para ejecutar y organizar las pruebas automatizadas. |
| ChromeDriver | Controlador que permite la comunicación entre Selenium y Google Chrome. |
| WebDriver Manager | Herramienta para gestionar la instalación de ChromeDriver. |
| Git | Control de versiones del proyecto. |
| GitHub | Plataforma para alojar y compartir el repositorio. |
| PyCharm | Entorno de desarrollo utilizado para escribir y ejecutar el código. |

### Técnicas de automatización aplicadas

- **Page Object Model (POM):** separación de los localizadores y métodos de interacción con la página en la clase `UrbanRoutesPage`.
- **Localizadores de Selenium:** utilización de ID, XPath, CSS Selector y Class Name para identificar elementos.
- **Explicit Waits:** uso de `WebDriverWait` y condiciones esperadas para esperar la disponibilidad y visibilidad de los elementos.
- **Assertions:** comprobaciones mediante `assert` para verificar los resultados esperados.
- **Keyboard Actions:** utilización de `Keys.TAB` para cambiar el enfoque del campo CVV y activar el botón de agregar tarjeta.
- **Browser Performance Logs:** utilización de registros de rendimiento de Chrome para recuperar el código de confirmación SMS mediante la función `retrieve_phone_code()`.

## 4. Estructura del proyecto

```text
qa-project-Urban-Routes-es/
│
├── data.py
├── helpers.py
├── page.py
├── test_main.py
└── README.md
```

**Descripción de los archivos:**

- `data.py`: contiene los datos de prueba utilizados en la automatización, como direcciones, número de teléfono, datos de tarjeta y mensaje para el conductor.
- `helpers.py`: contiene funciones auxiliares utilizadas durante las pruebas, incluida la recuperación del código de confirmación SMS.
- `page.py`: contiene la clase `UrbanRoutesPage`, sus localizadores y los métodos para interactuar con los elementos de la aplicación.
- `test_main.py`: contiene los casos de prueba y la secuencia automatizada para solicitar un taxi.
- `README.md`: documentación del proyecto e instrucciones de ejecución.

## 5. Requisitos previos

Antes de ejecutar las pruebas, es necesario tener instalado:

- Python.
- Google Chrome.
- Git (opcional, para clonar el repositorio).
- Un entorno de desarrollo como PyCharm o Visual Studio Code.

También se requiere conexión a Internet para acceder a la aplicación Urban Routes y descargar las dependencias necesarias.

## 6. Instalación y configuración

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/nightrainaven-create/qa-project-Urban-Routes-es.git
```

### Paso 2. Entrar en el directorio del proyecto

```bash
cd qa-project-Urban-Routes-es
```

### Paso 3. Instalar las dependencias

```bash
pip install selenium pytest webdriver-manager
```

## 7. Ejecución de las pruebas

Para ejecutar el caso de prueba completo, utiliza el siguiente comando desde el directorio raíz del proyecto:

```bash
pytest test_main.py
```

Para obtener información más detallada durante la ejecución:

```bash
pytest -v test_main.py
```

### Resultado esperado

Si todas las verificaciones se ejecutan correctamente, Pytest mostrará un resultado similar a:

```text
============================= test session starts =============================

test_main.py::TestUrbanRoutes::test_set_route PASSED

============================== 1 passed ==============================
```

El resultado `PASSED` indica que la prueba terminó correctamente y que las aserciones implementadas fueron satisfactorias.

## 8. Autor

Proyecto desarrollado como parte de las actividades prácticas del programa de formación QA Engineer de TripleTen.

**Repositorio:** [qa-project-Urban-Routes-es](https://github.com/nightrainaven-create/qa-project-Urban-Routes-es)
