from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class HomeWorkPage:
    def __init__(self, driver):
        self.driver = driver
        self.group_card = (By.CSS_SELECTOR, "#app > div > div.home-content > div > div > div > div > div.home__education > div.home__education-page > div > div:nth-child(2) > div.home-card__bot > div > div.avatar.baseavatar_go.home-card__bot-content-btn.baseavatar")
        self.navbar_hw = (By.CSS_SELECTOR, "#tabbar > div > div.tab-header > div.tab-header__wrapper > div:nth-child(4)")
        self.check_hw = (By.CSS_SELECTOR, "#app > div > div.container.container_mobile > div > div > div.tab-content.group-homeworks-tab-content > div > div > div > div:nth-child(2) > div.work-dropdown.homework-card_drop.grow")
        self.task_btn = (By.CSS_SELECTOR, "#app > div > div.container.container_mobile > div > div > div.tab-content.group-homeworks-tab-content > div > div > div > div:nth-child(2) > div.work-dropdown.homework-card_drop.grow.homework-card_drop-active > div.work-dropdown-content > div > button")
        self.comment_input = (By.CSS_SELECTOR, "#app > div > div.container.homework-page-container > div > div > div > div.solved-homework__materials > div.message-input.relative.solved-homework-input > div > div > label > textarea")
        self.send_btn = (By.CSS_SELECTOR, "#app > div > div.container.homework-page-container > div > div > div > div.solved-homework__materials > div.message-input.relative.solved-homework-input > button")

    def click_group_card(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.group_card)).click()

    def click_navbar_hw(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.navbar_hw)).click()

    def click_check_hw(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.check_hw)).click()

    def click_task_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.task_btn)).click()

    def enter_comment_input(self, phone_number):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.comment_input)).send_keys(phone_number)

    def click_send_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.send_btn)).click()