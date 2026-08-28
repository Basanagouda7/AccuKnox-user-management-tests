"""
Test Suite: Validate Updated User Details
Test Case ID: TC07
"""
import pytest
from Pages.admin_page import AdminPage
from Pages.edit_user_page import EditUserPage
from utils.test_data import UserTestData


class TestValidateUser:
    """TC07: Verify validation of updated user details in both Grid and Edit views."""

    def test_validate_updated_user_details(self, logged_in_admin, created_user):
        page = logged_in_admin["page"]
        admin_page: AdminPage = logged_in_admin["admin_page"]
        edit_user_page = EditUserPage(page)

        original_username = created_user["username"]
        updated_username = UserTestData.generate_username("val_user")

        # 1. Edit User details
        admin_page.search_user(username=original_username)
        admin_page.click_edit_user(original_username)
        
        edit_user_page.update_role("ESS")
        edit_user_page.update_status("Disabled")
        edit_user_page.update_username(updated_username)
        edit_user_page.click_save()

        # Wait for redirect back to System Users table
        admin_page.search_username_input.wait_for(state="visible", timeout=20000)

        # 2. Search and Validate Updated Details in Grid
        admin_page.search_user(username=updated_username)
        assert admin_page.is_user_in_table(updated_username), f"Updated user '{updated_username}' must appear in grid"

        row_data = admin_page.get_user_row_data(updated_username)
        assert row_data["username"] == updated_username, f"Grid username mismatch: {row_data['username']}"
        assert row_data["role"] == "ESS", f"Grid role expected 'ESS', got '{row_data['role']}'"
        assert row_data["status"] == "Disabled", f"Grid status expected 'Disabled', got '{row_data['status']}'"

        # 3. Open Edit view to validate persisted form values
        admin_page.click_edit_user(updated_username)
        assert edit_user_page.is_on_edit_user_page()
        assert edit_user_page.get_username() == updated_username, "Edit form username mismatch"
        assert edit_user_page.get_selected_role() == "ESS", "Edit form role mismatch"
        assert edit_user_page.get_selected_status() == "Disabled", "Edit form status mismatch"

        # Clean up
        edit_user_page.cancel_button.click()
        admin_page.search_username_input.wait_for(state="visible", timeout=20000)
        admin_page.search_user(username=updated_username)
        admin_page.click_delete_user(updated_username)
        admin_page.confirm_deletion()
