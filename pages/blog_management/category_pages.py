from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.common.exceptions import NoSuchElementException
from pages.base_page import BasePage


class CategoryPages(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

        self.add_blog_category_locator = (By.XPATH, "//button[normalize-space()='Add Blog Category']")
        self.category_name_locator = (By.XPATH, "//input[@name='name']")
        self.category_image_locator = (By.XPATH, "//span[normalize-space()='Select category image']")
        self.upload_image_locator = (By.XPATH, "//button[normalize-space()='Upload New Image']")
        self.click_image_locator = (By.XPATH, "//button[contains(@class,'group') and .//img]")

    def open_blog_category(self):
        self.click_element(self.blog_management_locator)
        self.click_element(self.blog_category_locator)

    def add_blog_category(self, category_name):
        self.click_element(self.add_blog_category_locator)
        self.enter_text(self.category_name_locator, category_name)
        self.click_element(self.category_image_locator)
        self.upload_file(self.upload_image_locator, "C:\Users\Dell\Desktop\Dome Infosys\Yatri Fly\test_data\Images\Nature\download (1).jpg")  # Ensure this image exists in the specified path
        # self.click_element(self.click_image_locator)
        self.click_element(self.submit_button_locator)