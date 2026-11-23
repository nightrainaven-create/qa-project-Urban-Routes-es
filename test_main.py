import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from page import UrbanRoutesPage


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        service = Service(ChromeDriverManager().install())
        cls.driver = webdriver.Chrome(service=service, options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

        # Paso intermedio: pulsar Pedir un taxi
        routes_page.click_request_taxi()

        # Paso 2: seleccionar tarifa Comfort
        routes_page.select_comfort()

        # Paso 3: introducir número de teléfono
        routes_page.click_phone_button()
        routes_page.set_phone(data.phone_number)
        routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        routes_page.set_sms_code(code)
        routes_page.click_confirm_sms()

        # Paso 4: abrir método de pago
        routes_page.click_payment_method()
        routes_page.click_add_card()
        routes_page.set_card_number(data.card_number)
        routes_page.set_card_code(data.card_code)
        routes_page.click_add_card_submit()
        routes_page.close_payment_method()

        # Paso 5: escribir mensaje para el conductor
        routes_page.set_message_for_driver(data.message_for_driver)

        # Paso 6: pedir manta y pañuelos
        routes_page.click_blanket_switch()

        # Paso 7: pedir dos helados
        routes_page.click_ice_cream_plus()
        routes_page.click_ice_cream_plus()

        # Paso 8: solicitar taxi y comprobar el modal de búsqueda
        routes_page.click_order_taxi()

        modal = routes_page.wait_for_search_taxi_modal()

        assert modal.is_displayed()

        # Paso 9: esperar la información del conductor
        driver_info = routes_page.wait_for_driver_info()
        assert driver_info

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

