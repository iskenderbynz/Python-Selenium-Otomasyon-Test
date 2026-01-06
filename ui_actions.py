from selenium.webdriver.common.by import By

class UIActions:

    def __init__(self, driver):
        self.driver = driver

    def type(self, element_id, text):
        self.driver.find_element(By.ID, element_id).send_keys(text)

    def click(self, element_id):
        self.driver.find_element(By.ID, element_id).click()

    def assert_error_exact(self, text):
        error = self.get_error_message()
        assert error == f"Epic sadface: {text}"

    def assert_error_contains(self, text):
        error = self.get_error_message().lower()
        assert text.lower() in error

    def assert_product_count(self, count):
        products = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        assert len(products) == int(count)
