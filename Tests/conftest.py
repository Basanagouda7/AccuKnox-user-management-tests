"""
Pytest configuration, fixtures, and hooks for Playwright tests.
"""
import pytest
from playwright.sync_api import Page, sync_playwright
from Pages.login_page import LoginPage
from Pages.admin_page import AdminPage
from Pages.add_user_page import AddUserPage
from utils.test_data import TestConfig, UserTestData


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context with default viewport and options."""
    return {
        **browser_context_args,
        "viewport": {
            "width": 1366,
            "height": 768,
        },
        "ignore_https_errors": True,
    }


@pytest.fixture
def logged_in_admin(page: Page):
    """
    Fixture that navigates to OrangeHRM, logs in as Admin,
    and navigates to the Admin / System Users page.
    """
    login_page = LoginPage(page)
    admin_page = AdminPage(page)
    
    login_page.navigate()
    login_page.login(TestConfig.ADMIN_USERNAME, TestConfig.ADMIN_PASSWORD)
    assert login_page.is_login_successful(), "Failed to log in with Admin credentials"
    
    admin_page.navigate_to_admin_module()
    assert admin_page.is_on_admin_module(), "Failed to navigate to Admin module"
    
    return {"page": page, "login_page": login_page, "admin_page": admin_page}


@pytest.fixture
def created_user(logged_in_admin):
    """
    Fixture that creates a fresh test user and yields user details.
    Ensures safe cleanup / deletion in teardown.
    """
    admin_page = logged_in_admin["admin_page"]
    page = logged_in_admin["page"]
    add_user_page = AddUserPage(page)
    
    # 1. Click Add
    admin_page.click_add_user()
    
    username = UserTestData.generate_username("fixt_user")
    password = UserTestData.generate_password()
    
    # 2. Fill and save
    add_user_page.select_role("Admin")
    emp_name = add_user_page.select_employee_name(UserTestData.EMPLOYEE_SEARCH_KEY)
    add_user_page.select_status("Enabled")
    add_user_page.enter_username(username)
    add_user_page.enter_password(password)
    add_user_page.enter_confirm_password(password)
    add_user_page.click_save()
    
    # Wait for return to admin table
    admin_page.search_username_input.wait_for(state="visible", timeout=15000)
    
    user_info = {
        "username": username,
        "password": password,
        "role": "Admin",
        "status": "Enabled",
        "employee_name": emp_name
    }
    
    yield user_info
    
    # Teardown: delete user if still present
    try:
        admin_page.search_user(username=username)
        if admin_page.is_user_in_table(username):
            admin_page.click_delete_user(username)
            admin_page.confirm_deletion()
    except Exception:
        pass
