"""
Page Object Model for the Login Page.
"""
from playwright.sync_api import Page, expect
from Pages.base_page import BasePage
from utils.test_data import TestConfig


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.login_card = page.locator(".orangehrm-login-card")
        self.error_alert = page.locator(".oxd-alert-content-text")
        
        # User profile dropdown (post-login)
        self.user_dropdown = page.locator(".oxd-userdropdown-tab")
        self.logout_link = page.locator("a[href*='logout']")
        self.dashboard_header = page.locator(".oxd-topbar-header-breadcrumb")

    def navigate(self, url: str = TestConfig.BASE_URL):
        """Navigate to OrangeHRM login URL and wait for input visibility."""
        self.page.goto(url, wait_until="commit", timeout=TestConfig.DEFAULT_TIMEOUT)
        self.username_input.wait_for(state="visible", timeout=TestConfig.DEFAULT_TIMEOUT)

    def login(self, username: str = TestConfig.ADMIN_USERNAME, password: str = TestConfig.ADMIN_PASSWORD):
        """Perform login action with supplied credentials."""
        self.username_input.wait_for(state="visible", timeout=TestConfig.DEFAULT_TIMEOUT)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        self.wait_for_spinner_to_disappear(timeout=TestConfig.DEFAULT_TIMEOUT)

    def is_login_successful(self) -> bool:
        """Verify successful login by checking dashboard header or profile avatar."""
        try:
            self.user_dropdown.wait_for(state="visible", timeout=30000)
            return True
        except Exception:
            return False

    def is_login_page_displayed(self) -> bool:
        """Verify the user is currently on the login page."""
        try:
            self.username_input.wait_for(state="visible", timeout=15000)
            return True
        except Exception:
            return False

    def logout(self):
        """Log out of the current session."""
        self.user_dropdown.click()
        self.logout_link.wait_for(state="visible", timeout=10000)
        self.logout_link.click()
        self.username_input.wait_for(state="visible", timeout=30000)

    def get_error_message(self) -> str:
        """Retrieve error message for invalid credentials."""
        try:
            self.error_alert.wait_for(state="visible", timeout=10000)
            return self.error_alert.inner_text().strip()
        except Exception:
            return ""
