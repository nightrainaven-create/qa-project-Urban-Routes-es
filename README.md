# Urban Routes – Automatización de Pruebas

## Descripción del proyecto

Este proyecto consiste en la automatización de pruebas funcionales de la aplicación web **Urban Routes**, con el objetivo de verificar el correcto funcionamiento de sus principales funcionalidades relacionadas con la solicitud de viajes.

Se desarrollaron pruebas automatizadas utilizando Python, Selenium y Pytest, siguiendo el patrón de diseño Page Object Model (POM) para organizar el código, facilitar su mantenimiento y mejorar su reutilización.

## Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar las pruebas.
- **Selenium WebDriver:** automatización de la interacción con el navegador.
- **Pytest:** ejecución y organización de los casos de prueba.
- **WebDriver Manager:** gestión automática del controlador del navegador.
- **Google Chrome:** navegador utilizado para ejecutar las pruebas.

## Estructura del proyecto

```text
qa-project-Urban-Routes-es/
│
├── data.py
├── page.py
├── test_main.py
└── README.md
```

### Descripción de los archivos

- `data.py`: contiene los datos de prueba utilizados durante la ejecución.
- `page.py`: contiene los localizadores y métodos para interactuar con los elementos de la aplicación.
- `test_main.py`: contiene los casos de prueba automatizados y sus respectivas validaciones.
- `README.md`: documentación general del proyecto.

## Pruebas automatizadas

Se implementaron ocho casos de prueba independientes:

| N.º | Caso de prueba | Validación |
|---|---|---|
| 1 | Configuración de la ruta | Verifica las direcciones de origen y destino. |
| 2 | Selección de tarifa Comfort | Comprueba que la tarifa Comfort esté seleccionada. |
| 3 | Confirmación del número telefónico | Verifica que el número confirmado aparezca en el formulario. |
| 4 | Agregar tarjeta bancaria | Comprueba que el método de pago seleccionado sea Tarjeta. |
| 5 | Mensaje para el conductor | Verifica que se muestre el mensaje «Vamos al museo» y que no aparezca el error de longitud máxima. |
| 6 | Manta y pañuelos | Comprueba que la opción esté activada. |
| 7 | Solicitud de dos helados | Verifica que el contador de helados tenga exactamente dos unidades. |
| 8 | Ventana de búsqueda de taxi | Comprueba que la ventana de búsqueda se muestre correctamente. |

## Arquitectura del proyecto

Se utilizó el patrón **Page Object Model (POM)** para separar la lógica de interacción con la interfaz de usuario de los casos de prueba.

Esta organización permite:

- Centralizar los localizadores de los elementos web.
- Reutilizar métodos de interacción.
- Mantener los casos de prueba independientes.
- Facilitar la actualización y el mantenimiento del código.
- Separar las acciones de las validaciones.

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/nightrainaven-create/qa-project-Urban-Routes-es.git
```

### 2. Acceder al directorio del proyecto

```bash
cd qa-project-Urban-Routes-es
```

### 3. Crear un entorno virtual

```bash
python -m venv .venv
```

### 4. Activar el entorno virtual

En Windows:

```bash
.venv\Scripts\activate
```

### 5. Instalar las dependencias

```bash
pip install selenium pytest webdriver-manager
```

## Ejecución de las pruebas

Para ejecutar todos los casos de prueba:

```bash
pytest -v
```

Para ejecutar un caso de prueba específico:

```bash
pytest -v test_main.py::TestUrbanRoutes::test_set_route
```

## Resultados de ejecución

Se ejecutaron los ocho casos de prueba automatizados y todos finalizaron correctamente.

**Resultado: 8 pruebas aprobadas de 8 ejecutadas (100 %).**

## Repositorio

[Consultar el código fuente en GitHub](https://github.com/nightrainaven-create/qa-project-Urban-Routes-es)
