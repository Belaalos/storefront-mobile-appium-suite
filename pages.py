"""Page objects for the Sauce Labs My Demo App (Android)."""

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException


class LoginPage:
    """Login screen reached from the side menu."""

    USERNAME = (AppiumBy.ACCESSIBILITY_ID, "Username input field")
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "Password input field")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Login button")
    ERROR_MESSAGE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/usernameErrorTV")

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def error_text(self):
        try:
            return self.driver.find_element(*self.ERROR_MESSAGE).text
        except NoSuchElementException:
            return ""


class CatalogPage:
    """Product list screen (the app home)."""

    PRODUCT_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
    CART_BADGE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartTV")

    def __init__(self, driver):
        self.driver = driver

    def product_titles(self):
        return [el.text for el in self.driver.find_elements(*self.PRODUCT_TITLE)]

    def open_product(self, index=0):
        self.driver.find_elements(*self.PRODUCT_TITLE)[index].click()

    def cart_count(self):
        try:
            return int(self.driver.find_element(*self.CART_BADGE).text)
        except (NoSuchElementException, ValueError):
            return 0


class ProductPage:
    """Product detail screen."""

    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
    TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")

    def __init__(self, driver):
        self.driver = driver

    def title(self):
        return self.driver.find_element(*self.TITLE).text

    def add_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART).click()
