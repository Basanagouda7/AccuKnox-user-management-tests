"""
Page Object Model for Admin / User Management Page.
"""
from playwright.sync_api import Page, Locator, expect
from Pages.base_page import BasePage


class AdminPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Navigation
        self.admin_menu_link = page.locator("a[href*='viewAdminModule'], span:text-is('Admin')")
        self.topbar_header = page.locator(".oxd-topbar-header-breadcrumb")
        
        # System Users Header and Buttons
        self.add_user_button = page.locator("button:has-text('Add'), button:has(.bi-plus)")
        
        # Search Panel Locators
        self.search_username_input = page.locator(".oxd-input-group:has(label:has-text('Username')) input")
        self.search_role_group = page.locator(".oxd-input-group:has(label:has-text('User Role'))")
        self.search_status_group = page.locator(".oxd-input-group:has(label:has-text('Status'))")
        self.search_employee_input = page.locator(".oxd-input-group:has(label:has-text('Employee Name')) input")
        self.search_button = page.locator("button[type='submit']:has-text('Search')")
        self.reset_button = page.locator("button[type='button']:has-text('Reset'), button:has-text('Reset')")
        
        # Grid and Records
        self.records_count_label = page.locator(".orangehrm-horizontal-padding span.oxd-text--span")
        self.table_cards = page.locator(".oxd-table-body .oxd-table-card")
        self.no_records_toast = page.locator(".oxd-toast-content--info:has-text('No Records Found'), .oxd-toast:has-text('No Records Found')")
        self.no_records_banner = page.locator("span:has-text('No Records Found'), .oxd-text:has-text('No Records Found')")

        # Delete Confirmation Modal Dialog
        self.delete_dialog = page.locator(".oxd-dialog-sheet")
        self.confirm_delete_button = page.locator(".oxd-dialog-sheet button:has-text('Yes, Delete'), button:has-text('Yes, Delete')")
        self.cancel_delete_button = page.locator(".oxd-dialog-sheet button:has-text('No, Cancel')")

    def navigate_to_admin_module(self):
        """Click Admin menu in the sidebar and wait for System Users table."""
        self.admin_menu_link.first.click()
        self.wait_for_spinner_to_disappear()
        self.search_username_input.wait_for(state="visible", timeout=20000)

    def is_on_admin_module(self) -> bool:
        """Verify navigation to Admin module."""
        try:
            self.search_username_input.wait_for(state="visible", timeout=20000)
            return True
        except Exception:
            return False

    def click_add_user(self):
        """Click the '+ Add' button to navigate to Add User page."""
        self.add_user_button.click()
        self.wait_for_spinner_to_disappear()

    def search_user(self, username: str = None, role: str = None, status: str = None, employee_name: str = None):
        """Filter system users by criteria and submit search."""
        self.search_username_input.wait_for(state="visible", timeout=20000)
        
        if username is not None:
            self.search_username_input.fill("")
            self.search_username_input.fill(username)

        if role is not None:
            self.select_dropdown_option(self.search_role_group, role)

        if status is not None:
            self.select_dropdown_option(self.search_status_group, status)

        if employee_name is not None:
            self.select_autocomplete_option(self.search_employee_input, employee_name)

        self.search_button.click()
        self.wait_for_spinner_to_disappear()
        self.page.wait_for_timeout(1500)

    def reset_search(self):
        """Reset search filters to default."""
        self.reset_button.click()
        self.wait_for_spinner_to_disappear()
        self.page.wait_for_timeout(1500)

    def get_records_count(self) -> str:
        """Get the record count label e.g., '(1) Record Found'."""
        try:
            self.records_count_label.wait_for(state="visible", timeout=12000)
            return self.records_count_label.inner_text().strip()
        except Exception:
            return ""

    def get_user_row(self, username: str) -> Locator:
        """Return the table card/row matching the username."""
        return self.page.locator(f".oxd-table-body .oxd-table-card:has-text('{username}')")

    def is_user_in_table(self, username: str, timeout: int = 15000) -> bool:
        """Check if a specific username row exists in the results table with auto-wait."""
        row = self.get_user_row(username)
        try:
            row.first.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def get_user_row_data(self, username: str) -> dict:
        """Extract column data for a given user row (Username, Role, Employee Name, Status)."""
        row = self.get_user_row(username).first
        row.wait_for(state="visible", timeout=15000)
        cells = row.locator(".oxd-table-cell")
        
        # In OrangeHRM table: [0] checkbox, [1] Username, [2] User Role, [3] Employee Name, [4] Status, [5] Actions
        return {
            "username": cells.nth(1).inner_text().strip() if cells.count() > 1 else "",
            "role": cells.nth(2).inner_text().strip() if cells.count() > 2 else "",
            "employee_name": cells.nth(3).inner_text().strip() if cells.count() > 3 else "",
            "status": cells.nth(4).inner_text().strip() if cells.count() > 4 else ""
        }

    def click_edit_user(self, username: str):
        """Click the edit (pencil) icon on the targeted user row."""
        row = self.get_user_row(username).first
        row.wait_for(state="visible", timeout=15000)
        edit_button = row.locator("button:has(.bi-pencil-fill), .bi-pencil-fill")
        edit_button.first.click()
        self.wait_for_spinner_to_disappear()

    def click_delete_user(self, username: str):
        """Click the delete (trash can) icon on the targeted user row."""
        row = self.get_user_row(username).first
        row.wait_for(state="visible", timeout=15000)
        delete_button = row.locator("button:has(.bi-trash), .bi-trash")
        delete_button.first.click()
        self.delete_dialog.wait_for(state="visible", timeout=15000)

    def confirm_deletion(self):
        """Click 'Yes, Delete' on the modal dialog."""
        self.confirm_delete_button.wait_for(state="visible", timeout=12000)
        self.confirm_delete_button.click()
        self.wait_for_spinner_to_disappear()
        self.page.wait_for_timeout(1500)

    def is_no_records_found(self) -> bool:
        """Check if 'No Records Found' message or notification appears."""
        try:
            count_text = self.get_records_count()
            if "No Records Found" in count_text or "0 Records" in count_text:
                return True
            return self.no_records_banner.is_visible() or self.no_records_toast.is_visible()
        except Exception:
            return False
