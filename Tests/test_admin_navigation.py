"""
Test Suite: Admin Module Navigation
Test Case ID: TC01
"""
import pytest
from playwright.sync_api import Page
from Pages.login_page import LoginPage
from Pages.admin_page import AdminPage
from utils.test_data import TestConfig


class TestAdminNavigation:
    """TC01: Verify navigation to Admin Module and User Management page."""

    def test_navigate_to_admin_module(self, page: Page):
        login_page = LoginPage(page)
        admin_page = AdminPage(page)

        # Step 1 & 2: Navigate to login and authenticate as Admin
        login_page.navigate()
        login_page.login(TestConfig.ADMIN_USERNAME, TestConfig.ADMIN_PASSWORD)
        assert login_page.is_login_successful(), "Expected successful login to Dashboard"

        # Step 3: Click 'Admin' in left sidebar
        admin_page.navigate_to_admin_module()

        # Step 4: Verify System Users page header and search panel are visible
        assert admin_page.is_on_admin_module(), "Expected System Users page to be visible"
        assert admin_page.search_username_input.is_visible(), "Username search input should be visible"
        assert admin_page.add_user_button.is_visible(), "'+ Add' button should be visible"
