"""
Test Suite: Add New User Functionality
Test Case IDs: TC02, TC03
"""
import pytest
from Pages.admin_page import AdminPage
from Pages.add_user_page import AddUserPage
from utils.test_data import UserTestData


class TestAddUser:
    """Tests covering User Creation and Form Validations."""

    def test_add_new_user_success(self, logged_in_admin):
        """TC02: Verify adding a new System User with valid details."""
        page = logged_in_admin["page"]
        admin_page: AdminPage = logged_in_admin["admin_page"]
        add_user_page = AddUserPage(page)

        # 1. Click '+ Add'
        admin_page.click_add_user()
        assert add_user_page.is_on_add_user_page(), "Expected Add User form to be displayed"

        # Generate unique test data
        username = UserTestData.generate_username("newadmin")
        password = UserTestData.generate_password()

        # 2. Fill User Role, Employee Name, Status, Username, Passwords and Save
        add_user_page.select_role("Admin")
        selected_employee = add_user_page.select_employee_name(UserTestData.EMPLOYEE_SEARCH_KEY)
        assert selected_employee != "", "Expected an employee to be selected from autocomplete"

        add_user_page.select_status("Enabled")
        add_user_page.enter_username(username)
        add_user_page.enter_password(password)
        add_user_page.enter_confirm_password(password)
        add_user_page.click_save()

        # 3. Verify return to System Users list
        assert admin_page.is_on_admin_module(), "Expected redirect back to System Users list"

        # 4. Search for newly added user and verify presence
        admin_page.search_user(username=username)
        assert admin_page.is_user_in_table(username), f"Created user '{username}' should appear in search results"

        # Clean up created user
        admin_page.click_delete_user(username)
        admin_page.confirm_deletion()

    def test_add_user_form_validation(self, logged_in_admin):
        """TC03: Verify input validation on Add User form (Mandatory fields & Password mismatch)."""
        page = logged_in_admin["page"]
        admin_page: AdminPage = logged_in_admin["admin_page"]
        add_user_page = AddUserPage(page)

        # 1. Navigate to Add User page
        admin_page.click_add_user()
        assert add_user_page.is_on_add_user_page()

        # 2. Click 'Save' without filling mandatory fields
        add_user_page.click_save()
        errors = add_user_page.get_validation_errors()
        assert len(errors) > 0, "Expected inline validation errors for required fields"
        assert any("Required" in err for err in errors), "Validation should display 'Required' for blank fields"

        # 3. Verify Password mismatch validation
        add_user_page.enter_password("ValidPassword123!")
        add_user_page.enter_confirm_password("MismatchPassword456!")
        add_user_page.click_save()
        
        errors_mismatch = add_user_page.get_validation_errors()
        assert any("Passwords do not match" in err for err in errors_mismatch), \
            "Expected 'Passwords do not match' error for mismatched password inputs"
