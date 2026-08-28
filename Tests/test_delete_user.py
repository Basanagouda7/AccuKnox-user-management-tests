"""
Test Suite: Delete User and Post-Deletion Validation
Test Case IDs: TC08, TC09
"""
import pytest
from Pages.admin_page import AdminPage
from utils.test_data import UserTestData


class TestDeleteUser:
    """Tests covering Deletion modal confirmation and Post-Deletion Verification."""

    def test_delete_user_and_validate_removal(self, logged_in_admin, created_user):
        """TC08 & TC09: Verify deleting the user with modal confirmation and validate removal."""
        admin_page: AdminPage = logged_in_admin["admin_page"]
        username = created_user["username"]

        # 1. Search for created user
        admin_page.search_user(username=username)
        assert admin_page.is_user_in_table(username), f"User '{username}' must be present before deletion"

        # 2. TC08: Click Delete icon and verify Confirmation Dialog appears
        admin_page.click_delete_user(username)
        assert admin_page.delete_dialog.is_visible(), "Expected deletion confirmation dialog to be displayed"
        assert admin_page.confirm_delete_button.is_visible(), "Expected 'Yes, Delete' button in dialog"

        # 3. Confirm Deletion
        admin_page.confirm_deletion()

        # 4. TC09: Search for the deleted username and verify 'No Records Found'
        admin_page.search_user(username=username)
        assert not admin_page.is_user_in_table(username), f"Deleted user '{username}' should no longer exist in the table"
        assert admin_page.is_no_records_found(), "Expected 'No Records Found' status after searching for deleted user"
