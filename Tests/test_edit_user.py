"""
Test Suite: Edit Existing User
Test Case ID: TC06
"""
import pytest
from Pages.admin_page import AdminPage
from Pages.edit_user_page import EditUserPage
from utils.test_data import UserTestData


class TestEditUser:
    """TC06: Verify editing all possible details of an existing user."""

    def test_edit_user_details(self, logged_in_admin, created_user):
        page = logged_in_admin["page"]
        admin_page: AdminPage = logged_in_admin["admin_page"]
        edit_user_page = EditUserPage(page)

        original_username = created_user["username"]
        updated_username = UserTestData.generate_username("edited_user")
        new_password = UserTestData.generate_edited_password()

        # 1. Search for created user and click Edit
        admin_page.search_user(username=original_username)
        assert admin_page.is_user_in_table(original_username), f"User '{original_username}' not found for editing"
        admin_page.click_edit_user(original_username)

        # 2. Verify Edit page
        assert edit_user_page.is_on_edit_user_page(), "Expected Edit User screen"

        # 3. Update User Role to 'ESS', Status to 'Disabled', Username to updated value
        edit_user_page.update_role("ESS")
        edit_user_page.update_status("Disabled")
        edit_user_page.update_username(updated_username)

        # 4. Toggle Change Password and enter new credentials
        edit_user_page.toggle_change_password(new_password)

        # 5. Click Save
        edit_user_page.click_save()

        # 6. Verify return to System Users table and updated user can be found
        admin_page.search_username_input.wait_for(state="visible", timeout=20000)
        assert admin_page.is_on_admin_module(), "Expected return to System Users list after saving edits"
        admin_page.search_user(username=updated_username)
        assert admin_page.is_user_in_table(updated_username), f"Updated username '{updated_username}' should be found"

        # Clean up edited user
        admin_page.click_delete_user(updated_username)
        admin_page.confirm_deletion()
