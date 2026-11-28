from pages import CatalogPage, ProductPage


def test_product_detail_shows_title(driver):
    catalog = CatalogPage(driver)
    first = catalog.product_titles()[0]
    catalog.open_product(0)
    assert ProductPage(driver).title() == first


def test_add_to_cart_updates_badge(driver):
    catalog = CatalogPage(driver)
    assert catalog.cart_count() == 0
    catalog.open_product(0)
    ProductPage(driver).add_to_cart()
    driver.back()
    assert catalog.cart_count() == 1
