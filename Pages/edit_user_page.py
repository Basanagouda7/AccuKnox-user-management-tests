"""
Page Object Model for the Edit User Page.
"""
from playwright.sync_api import Page, Locator, expect
from Pages.base_page import BasePage


class EditUserPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_header = page.locator(".orangehrm-main-title:has-text('Edit User')")
        
        # Form Groups
        self.role_group = page.locator(".oxd-input-group:has(label:has-text('User Role'))")
        self.employee_input = page.locator(".oxd-input-group:has(label:has-text('Employee Name')) input")
        self.status_group = page.locator(".oxd-input-group:has(label:has-text('Status'))")
        self.username_input = page.locator(".oxd-input-group:has(label:has-text('Username')) input")
        
        # Change Password Toggle and fields
        self.change_password_checkbox = page.locator(".oxd-checkbox-wrapper input[type='checkbox'], .oxd-checkbox-input")
        self.change_password_label = page.locator("label:has-text('Yes'), .oxd-checkbox-wrapper label")
        self.password_input = page.locator(".oxd-input-group:has(label:text-is('Password')) input[type='password']")
        self.confirm_password_input = page.locator(".oxd-input-group:has(label:has-text('Confirm Password')) input[type='password']")
        
        # Actions
        self.save_button = page.locator("button[type='submit']:has-text('Save')")
        self.cancel_button = page.locator("button:has-text('Cancel')")

    def is_on_edit_user_page(self) -> bool:
        """Verify that the Edit User screen is loaded."""
        try:
            self.page_header.wait_for(state="visible", timeout=15000)
            return True
        except Exception:
            return False

    def get_username(self, timeout: int = 15000) -> str:
        """Get current value in the username field after AJAX population."""
        self.username_input.wait_for(state="visible", timeout=timeout)
        try:
            expect(self.username_input).not_to_have_value("", timeout=timeout)
        except Exception:
            pass
        return self.username_input.input_value()

    def get_selected_role(self, timeout: int = 15000) -> str:
        """Get currently selected User Role text after AJAX population."""
        role_label = self.role_group.locator(".oxd-select-text-input")
        role_label.wait_for(state="visible", timeout=timeout)
        try:
            expect(role_label).not_to_have_text("-- Select --", timeout=timeout)
        except Exception:
            pass
        return role_label.inner_text().strip()

    def get_selected_status(self, timeout: int = 15000) -> str:
        """Get currently selected Status text after AJAX population."""
        status_label = self.status_group.locator(".oxd-select-text-input")
        status_label.wait_for(state="visible", timeout=timeout)
        try:
            expect(status_label).not_to_have_text("-- Select --", timeout=timeout)
        except Exception:
            pass
        return status_label.inner_text().strip()

    def update_role(self, new_role: str):
        """Update User Role."""
        self.select_dropdown_option(self.role_group, new_role)

    def update_status(self, new_status: str):
        """Update Status."""
        self.select_dropdown_option(self.status_group, new_status)

    def update_username(self, new_username: str):
        """Clear and enter new username."""
        self.username_input.wait_for(state="visible", timeout=10000)
        # Ensure field is loaded before updating
        self.get_username()
        self.username_input.fill("")
        self.username_input.fill(new_username)

    def toggle_change_password(self, new_password: str):
        """Click Change Password toggle and enter new passwords."""
        self.change_password_label.first.click()
        self.password_input.wait_for(state="visible", timeout=8000)
        self.password_input.fill(new_password)
        self.confirm_password_input.fill(new_password)

    def click_save(self):
        """Submit the updated form."""
        self.save_button.click()
        self.wait_for_spinner_to_disappear()
