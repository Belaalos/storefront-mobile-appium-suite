from pages import CatalogPage, LoginPage


def open_login(driver):
    driver.find_element("accessibility id", "View menu").click()
    driver.find_element("accessibility id", "Login Menu Item").click()


def test_valid_login_lands_on_catalog(driver):
    open_login(driver)
    LoginPage(driver).login("bob@example.com", "10203040")
    assert len(CatalogPage(driver).product_titles()) > 0


def test_locked_out_user_sees_error(driver):
    open_login(driver)
    page = LoginPage(driver)
    page.login("alice@example.com", "10203040")
    assert "locked out" in page.error_text().lower()


def test_empty_username_shows_error(driver):
    open_login(driver)
    page = LoginPage(driver)
    page.login("", "10203040")
    assert page.error_text() != ""
