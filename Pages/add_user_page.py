"""
Page Object Model for the Add User Page.
"""
from playwright.sync_api import Page, Locator, expect
from Pages.base_page import BasePage


class AddUserPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_header = page.locator(".orangehrm-main-title:has-text('Add User')")
        
        # Form Input Groups
        self.role_group = page.locator(".oxd-input-group:has(label:has-text('User Role'))")
        self.employee_input = page.locator(".oxd-input-group:has(label:has-text('Employee Name')) input")
        self.status_group = page.locator(".oxd-input-group:has(label:has-text('Status'))")
        self.username_input = page.locator(".oxd-input-group:has(label:has-text('Username')) input")
        
        # Password inputs
        self.password_input = page.locator(".oxd-input-group:has(label:text-is('Password')) input[type='password']")
        self.confirm_password_input = page.locator(".oxd-input-group:has(label:has-text('Confirm Password')) input[type='password']")
        
        # Action Buttons
        self.save_button = page.locator("button[type='submit']:has-text('Save')")
        self.cancel_button = page.locator("button:has-text('Cancel')")
        
        # Validation error messages
        self.field_errors = page.locator(".oxd-input-field-error-message")

    def is_on_add_user_page(self) -> bool:
        """Verify navigation to Add User page."""
        try:
            self.page_header.wait_for(state="visible", timeout=10000)
            return True
        except Exception:
            return False

    def select_role(self, role: str = "Admin"):
        """Select User Role from dropdown."""
        self.select_dropdown_option(self.role_group, role)

    def select_employee_name(self, search_key: str = "a", exact_match: str = None) -> str:
        """Type and pick employee from autocomplete dropdown. Returns selected employee name."""
        return self.select_autocomplete_option(self.employee_input, search_key, exact_match)

    def select_status(self, status: str = "Enabled"):
        """Select Status from dropdown."""
        self.select_dropdown_option(self.status_group, status)

    def enter_username(self, username: str):
        """Enter username into input."""
        self.username_input.fill(username)

    def enter_password(self, password: str):
        """Enter password."""
        self.password_input.fill(password)

    def enter_confirm_password(self, confirm_password: str):
        """Enter confirmation password."""
        self.confirm_password_input.fill(confirm_password)

    def click_save(self):
        """Click the Save button and wait for response."""
        self.save_button.click()
        self.wait_for_spinner_to_disappear()

    def create_user(self, role: str, employee_search_key: str, status: str, username: str, password: str, confirm_password: str = None) -> str:
        """Convenience helper to fill complete form and submit. Returns employee name chosen."""
        self.select_role(role)
        selected_emp = self.select_employee_name(employee_search_key)
        self.select_status(status)
        self.enter_username(username)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password if confirm_password is not None else password)
        self.click_save()
        return selected_emp

    def get_validation_errors(self) -> list:
        """Retrieve all active inline field validation error texts."""
        self.page.wait_for_timeout(500)
        errors = []
        count = self.field_errors.count()
        for i in range(count):
            errors.append(self.field_errors.nth(i).inner_text().strip())
        return errors
