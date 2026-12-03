import pytest
import allure

from pages.blog_management.category_pages import CategoryPages
from pages.login_page import LoginPage
from utilities.assertion_helpers import AssertionHelpers
from config.credentials import Credentials
from utilities.screenshot_utils import ScreenshotUtils


@allure.feature("Blog Category Tests")
@allure.title("Verify adding a new blog category")
@allure.story("Add Blog Category")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("category_name", ["Test Category"])
def test_add_blog_category(driver, category_name):
    category_page = CategoryPages(driver)
    login_page = LoginPage(driver)

    with allure.step("Open login page"):
        login_page.open_page()

    with allure.step("Login to the application"):
        login_page.login(Credentials.EMAIL, Credentials.PASSWORD)

    with allure.step("Open blog category page"):
        category_page.open_blog_category()

    with allure.step("Add a new blog category"):
        category_page.add_blog_category(category_name)

    with allure.step("Verify successful addition of the blog category"):
        actual_message = category_page.get_element_text(
            category_page.message_locator
        )

        AssertionHelpers.assert_text_contains(
            actual_message,
            "Blog category created successfully"
        )

    with allure.step("Take screenshot after adding blog category"):
        ScreenshotUtils.take_screenshot(driver, "blog_category_added.png")

@allure.feature("Blog Category Tests")
@allure.title("Verify adding a blog category with an existing name")
@allure.story("Add Blog Category with Existing Name")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("existing_category_name", ["Test Category"])
def test_add_blog_category_with_existing_name(driver, existing_category_name):
    category_page = CategoryPages(driver)
    login_page = LoginPage(driver)

    with allure.step("Open login page"):
        login_page.open_page()

    with allure.step("Login to the application"):
        login_page.login(Credentials.EMAIL, Credentials.PASSWORD)

    with allure.step("Open blog category page"):
        category_page.open_blog_category()

    with allure.step("Attempt to add a blog category with an existing name"):
        category_page.add_blog_category(existing_category_name)  # Assuming this name already exists

    with allure.step("Verify error message for existing category name"):
        actual_message = category_page.get_element_text(
            category_page.message_locator
        )

        AssertionHelpers.assert_text_contains(
            actual_message,
            "A record with this slug already exists"
        )

    with allure.step("Take screenshot after attempting to add existing blog category"):
        ScreenshotUtils.take_screenshot(driver, "blog_category_existing_name.png")



def test_add_blog_category_with_empty_name(driver):
    category_page = CategoryPages(driver)
    login_page = LoginPage(driver)

    with allure.step("Open login page"):
        login_page.open_page()

    with allure.step("Login to the application"):
        login_page.login(Credentials.EMAIL, Credentials.PASSWORD)

    with allure.step("Open blog category page"):
        category_page.open_blog_category()

    with allure.step("Attempt to add a blog category with an empty name"):
        category_page.add_blog_category("")  # Empty name

    with allure.step("Verify error message for empty category name"):
        actual_message = category_page.get_element_text(
            category_page.inline_error_locator
        )

        AssertionHelpers.assert_text_contains(
            actual_message,
            "Category name is required"
        )

    with allure.step("Take screenshot after attempting to add empty blog category"):
        ScreenshotUtils.take_screenshot(driver, "blog_category_empty_name.png")