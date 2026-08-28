"""
Test Suite: Complete End-to-End User Management Lifecycle
Covers: Navigate Admin -> Add User -> Search User -> Edit User -> Validate Updates -> Delete User -> Verify Deletion
"""
import pytest
from playwright.sync_api import Page
from Pages.login_page import LoginPage
from Pages.admin_page import AdminPage
from Pages.add_user_page import AddUserPage
from Pages.edit_user_page import EditUserPage
from utils.test_data import TestConfig, UserTestData


class TestUserManagementE2E:
    """Complete E2E test executing the whole user management lifecycle in a continuous workflow."""

    def test_complete_user_management_e2e_flow(self, page: Page):
        login_page = LoginPage(page)
        admin_page = AdminPage(page)
        add_user_page = AddUserPage(page)
        edit_user_page = EditUserPage(page)

        # 1. Login to AUT
        login_page.navigate()
        login_page.login(TestConfig.ADMIN_USERNAME, TestConfig.ADMIN_PASSWORD)
        assert login_page.is_login_successful(), "Admin login failed"

        # 2. Navigate to Admin Module
        admin_page.navigate_to_admin_module()
        assert admin_page.is_on_admin_module(), "Failed to navigate to Admin module"

        # 3. Add a New User
        admin_page.click_add_user()
        assert add_user_page.is_on_add_user_page(), "Failed to open Add User page"

        initial_username = UserTestData.generate_username("e2e_user")
        initial_password = UserTestData.generate_password()

        add_user_page.select_role("Admin")
        selected_emp = add_user_page.select_employee_name(UserTestData.EMPLOYEE_SEARCH_KEY)
        add_user_page.select_status("Enabled")
        add_user_page.enter_username(initial_username)
        add_user_page.enter_password(initial_password)
        add_user_page.enter_confirm_password(initial_password)
        add_user_page.click_save()

        # 4. Search Newly Created User
        assert admin_page.is_on_admin_module(), "Failed to return to Admin page"
        admin_page.search_user(username=initial_username)
        assert admin_page.is_user_in_table(initial_username), f"User '{initial_username}' not found after creation"

        # 5. Edit all possible User Details (Role -> ESS, Status -> Disabled, Username -> updated, Password -> new)
        admin_page.click_edit_user(initial_username)
        assert edit_user_page.is_on_edit_user_page(), "Failed to open Edit User page"

        updated_username = UserTestData.generate_username("e2e_edited")
        updated_password = UserTestData.generate_edited_password()

        edit_user_page.update_role("ESS")
        edit_user_page.update_status("Disabled")
        edit_user_page.update_username(updated_username)
        edit_user_page.toggle_change_password(updated_password)
        edit_user_page.click_save()

        # 6. Validate Updated Details in Grid and Edit View
        assert admin_page.is_on_admin_module(), "Failed to return to Admin page after editing"
        admin_page.search_user(username=updated_username)
        assert admin_page.is_user_in_table(updated_username), f"Updated user '{updated_username}' not found"

        grid_data = admin_page.get_user_row_data(updated_username)
        assert grid_data["username"] == updated_username, "Updated username not reflected in grid"
        assert grid_data["role"] == "ESS", "Updated role not reflected in grid"
        assert grid_data["status"] == "Disabled", "Updated status not reflected in grid"

        # 7. Delete User with confirmation
        admin_page.click_delete_user(updated_username)
        assert admin_page.delete_dialog.is_visible(), "Delete confirmation dialog did not appear"
        admin_page.confirm_deletion()

        # 8. Post-Deletion Verification
        admin_page.search_user(username=updated_username)
        assert not admin_page.is_user_in_table(updated_username), "Deleted user still present in table"
        assert admin_page.is_no_records_found(), "Search for deleted user did not return 'No Records Found'"
