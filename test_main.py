
import data
from selenium import webdriver
from page import UrbanRoutesPage


# no modificar
def retrieve_phone_code(driver) -> str:
    """
    Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación.
    """
    import json
    import time
    from selenium.common import WebDriverException

    code = None
    for i in range(10):
        try:
            logs = [
                log["message"]
                for log in driver.get_log('performance')
                if log.get("message")
                and 'api/v1/number?number' in log.get("message")
            ]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': message_data["params"]["requestId"]}
                )
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue

        if not code:
            raise Exception(
                "No se encontró el código de confirmación del teléfono.\n"
                "Utiliza 'retrieve_phone_code' solo después de haber solicitado "
                "el código en tu aplicación."
            )
        return code


class TestUrbanRoutes:

    def setup_method(self):
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager

        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)

        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    # Preparar la ruta
    def set_route(self):
        self.routes_page.set_route(
            data.address_from,
            data.address_to
        )

    # Preparar la ruta y seleccionar Comfort
    def select_comfort(self):
        self.set_route()
        self.routes_page.click_request_taxi()
        self.routes_page.select_comfort()

    # Confirmar el teléfono
    def confirm_phone(self):
        self.routes_page.click_phone_button()
        self.routes_page.set_phone(data.phone_number)
        self.routes_page.click_next_button()

        code = retrieve_phone_code(self.driver)
        self.routes_page.set_sms_code(code)
        self.routes_page.click_confirm_sms()

    # Agregar tarjeta
    def add_card(self):
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_add_card_submit()
        self.routes_page.close_payment_method()

    # Prueba 1: configurar direcciones
    def test_set_route(self):
        self.set_route()

        assert self.routes_page.get_from() == data.address_from
        assert self.routes_page.get_to() == data.address_to

    # Prueba 2: seleccionar Comfort
    def test_select_comfort(self):
        self.select_comfort()

        assert self.routes_page.is_comfort_selected()

    # Prueba 3: confirmar teléfono
    def test_phone_number(self):
        self.select_comfort()
        self.confirm_phone()

        assert self.routes_page.get_confirmed_phone() == data.phone_number

    # Prueba 4: agregar tarjeta
    def test_add_card(self):
        self.select_comfort()
        self.confirm_phone()
        self.add_card()

        assert self.routes_page.get_payment_method() == "Tarjeta"

    # Prueba 5: escribir mensaje para el conductor
    def test_message_for_driver(self):
        self.select_comfort()
        self.confirm_phone()
        self.add_card()

        self.routes_page.set_message_for_driver(data.message_for_driver)

        assert self.routes_page.get_driver_message() == data.message_for_driver
        assert not self.routes_page.is_message_length_error_displayed()

    # Prueba 6: solicitar manta y pañuelos
    def test_blanket_and_tissues(self):
        self.select_comfort()
        self.confirm_phone()
        self.add_card()

        self.routes_page.click_blanket_switch()

        assert self.routes_page.is_blanket_selected()

    # Prueba 7: solicitar dos helados
    def test_two_ice_creams(self):
        self.select_comfort()
        self.confirm_phone()
        self.add_card()

        self.routes_page.click_ice_cream_plus()
        self.routes_page.click_ice_cream_plus()

        assert self.routes_page.get_ice_cream_count() == 2

    # Prueba 8: comprobar el modal de búsqueda
    def test_search_taxi_modal(self):
        self.select_comfort()
        self.confirm_phone()
        self.add_card()

        self.routes_page.set_message_for_driver(data.message_for_driver)
        self.routes_page.click_blanket_switch()
        self.routes_page.click_ice_cream_plus()
        self.routes_page.click_ice_cream_plus()

        self.routes_page.click_order_taxi()

        modal = self.routes_page.wait_for_search_taxi_modal()
        assert modal.is_displayed()

    def teardown_method(self):
        self.driver.quit()

