import pytest
from selenium import webdriver


@pytest.fixture(params=["chrome", "edge", "firefox"])
def driver(request):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    elif request.param == "edge":
        browser = webdriver.Edge()
    elif request.param == "firefox":
        browser = webdriver.Firefox()


    browser.maximize_window()
    browser.implicitly_wait(10)
    yield browser
    browser.quit()