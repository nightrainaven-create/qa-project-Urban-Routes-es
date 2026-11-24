
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:

    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    request_taxi_button = (By.XPATH, "//button[text()='Pedir un taxi']")

    comfort_button = (
        By.XPATH,
        "//div[@class='tcard-title' and text()='Comfort']"
    )

    comfort_active = (
        By.XPATH,
        "//div[contains(@class,'tcard') and contains(@class,'active')][.//div[@class='tcard-title' and text()='Comfort']]"
    )

    phone_field = (By.ID, 'phone')
    confirmed_phone = (By.CLASS_NAME, 'np-text')
    phone_button = (By.CLASS_NAME, 'np-button')

    next_button = (
        By.XPATH,
        "//button[@type='submit' and text()='Siguiente']"
    )

    sms_code_field = (By.ID, 'code')

    confirm_sms_button = (
        By.XPATH,
        "//button[@type='submit' and text()='Confirmar']"
    )

    payment_method_button = (
        By.XPATH,
        "//div[contains(@class,'pp-button')][.//div[text()='Método de pago']]"
    )

    add_card_button = (
        By.XPATH,
        "//div[@class='pp-title' and text()='Agregar tarjeta']"
    )

    payment_method_title = (
        By.XPATH,
        "//div[@class='pp-value-text' and text()='Tarjeta']"
    )

    card_number_field = (By.ID, 'number')
    card_code_field = (By.CSS_SELECTOR, ".card-code-input input")

    add_card_submit_button = (
        By.XPATH,
        "//button[@type='submit' and text()='Agregar']"
    )

    close_payment_button = (
        By.CSS_SELECTOR,
        "button.close-button.section-close"
    )

    message_field = (By.ID, 'comment')

    message_length_error = (
        By.XPATH,
        "//div[@class='error' and text()='Longitud máxima 24']"
    )

    blanket_switch = (
        By.XPATH,
        "//div[@class='r-sw-container'][.//div[text()='Manta y pañuelos']]//div[@class='r-sw']"
    )

    blanket_checkbox = (
        By.CSS_SELECTOR,
        ".r-sw .switch-input"
    )

    ice_cream_plus_button = (
        By.XPATH,
        "//div[@class='r-counter-container'][.//div[@class='r-counter-label' and text()='Helado']]//div[@class='counter-plus']"
    )

    ice_cream_counter = (
        By.XPATH,
        "//div[@class='r-counter-container'][.//div[@class='r-counter-label' and text()='Helado']]//div[@class='counter-value']"
    )

    order_taxi_button = (By.CSS_SELECTOR, "button.smart-button")

    search_taxi_modal = (By.CSS_SELECTOR, "div.order.shown")

    driver_rating = (By.CLASS_NAME, 'order-btn-rating')

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        from_field = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(self.from_field)
        )
        from_field.send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def click_request_taxi(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.request_taxi_button)
        )
        button.click()

    def select_comfort(self):
        comfort = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.comfort_button)
        )
        comfort.click()

    def is_comfort_selected(self):
        return len(self.driver.find_elements(*self.comfort_active)) > 0

    def set_phone(self, phone_number):
        phone = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(self.phone_field)
        )
        phone.send_keys(phone_number)

    def get_confirmed_phone(self):
        phone = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.confirmed_phone
            )
        )
        return phone.text

    def click_phone_button(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.phone_button)
        )
        button.click()

    def click_next_button(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.next_button)
        )
        button.click()

    def set_sms_code(self, code):
        sms_code = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(self.sms_code_field)
        )
        sms_code.send_keys(code)

    def click_confirm_sms(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.confirm_sms_button)
        )
        button.click()

    def click_payment_method(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_button
            )
        )
        button.click()

    def click_add_card(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(self.add_card_button)
        )
        button.click()

    def get_payment_method(self):
        payment = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.payment_method_title
            )
        )
        return payment.text

    def set_card_number(self, card_number):
        card = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_field
            )
        )
        card.send_keys(card_number)

    def set_card_code(self, card_code):
        code = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.card_code_field
            )
        )
        code.send_keys(card_code)
        code.send_keys(Keys.TAB)

    def click_add_card_submit(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_submit_button
            )
        )
        button.click()

    def close_payment_method(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            lambda driver: next(
                (
                    element
                    for element in driver.find_elements(
                        *self.close_payment_button
                    )
                    if element.is_displayed() and element.is_enabled()
                ),
                False
            )
        )
        button.click()

    def set_message_for_driver(self, message):
        message_field = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.message_field
            )
        )
        message_field.send_keys(message)

    def get_driver_message(self):
        message_field = self.driver.find_element(*self.message_field)
        return message_field.get_attribute('value')

    def is_message_length_error_displayed(self):
        errors = self.driver.find_elements(*self.message_length_error)
        return any(error.is_displayed() for error in errors)

    def click_blanket_switch(self):
        switch = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(
                self.blanket_switch
            )
        )
        switch.click()

    def is_blanket_selected(self):
        checkbox = self.driver.find_element(*self.blanket_checkbox)
        return checkbox.is_selected()

    def click_ice_cream_plus(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(
                self.ice_cream_plus_button
            )
        )
        button.click()

    def get_ice_cream_count(self):
        counter = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.visibility_of_element_located(
                self.ice_cream_counter
            )
        )
        return int(counter.text)

    def click_order_taxi(self):
        button = WebDriverWait(self.driver, timeout=10).until(
            expected_conditions.element_to_be_clickable(
                self.order_taxi_button
            )
        )
        button.click()

    def wait_for_search_taxi_modal(self):
        return WebDriverWait(self.driver, timeout=20).until(
            expected_conditions.visibility_of_element_located(
                self.search_taxi_modal
            )
        )

    def wait_for_driver_info(self):
        rating = WebDriverWait(self.driver, timeout=180).until(
            expected_conditions.visibility_of_element_located(
                self.driver_rating
            )
        )

        driver_group = rating.find_element(By.XPATH, "..")

        return driver_group.text
