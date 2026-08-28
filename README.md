# AccuKnox-user-management-tests

End-to-End User Management Automation Framework for **OrangeHRM** built with **Playwright (Python)** and **Pytest** using the **Page Object Model (POM)** pattern.

---

## 📌 Project Overview

This repository contains the complete solution for **AccuKnox QA Trainee Practical Assessment — Problem Statement 1 (User Management E2E Flow)**.

### Application Under Test (AUT):
- **URL**: `https://opensource-demo.orangehrmlive.com/web/index.php/auth/login`
- **Default Credentials**: `Admin` / `admin123`

---

## 🛠️ Tech Stack & Versions

- **Language**: Python 3.12+
- **Testing Framework**: `pytest` 9.1.1
- **Automation Engine**: `Playwright` 1.62.0 (`pytest-playwright`)
- **Pattern**: Page Object Model (POM)
- **Browser**: Chromium

---

## 📁 Repository Structure

```text
AccuKnox-user-management-tests/
├── Pages/
│   ├── __init__.py
│   ├── base_page.py           # Base page with explicit waits, dropdown & autocomplete helpers
│   ├── login_page.py          # Login and session handling
│   ├── admin_page.py          # User management table, search filters, and delete modal
│   ├── add_user_page.py       # Add user form and field validation handlers
│   └── edit_user_page.py      # Edit user form, change password toggle, and update handlers
├── Tests/
│   ├── __init__.py
│   ├── conftest.py            # Fixtures (browser context, login, test user teardown)
│   ├── test_admin_navigation.py # TC01: Navigation to Admin Module
│   ├── test_add_user.py       # TC02: Add User Success, TC03: Form Validations
│   ├── test_search_user.py    # TC04: Search by Username, TC05: Role & Status Filters
│   ├── test_edit_user.py      # TC06: Edit User Details & Password
│   ├── test_validate_user.py  # TC07: Validate Updated Details in Grid & Form
│   ├── test_delete_user.py    # TC08: Modal Delete, TC09: Post-Deletion Verification
│   └── test_e2e_flow.py       # Complete continuous E2E Lifecycle Flow
├── utils/
│   ├── __init__.py
│   └── test_data.py           # Test configurations & dynamic data generators
├── Manual_Test_Cases_OrangeHRM.md  # Detailed Manual Test Case Suite
├── Manual_Test_Cases_OrangeHRM.csv # Excel / Google Sheets Importable CSV
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Project dependencies
├── .gitignore                 # Git ignore rules
└── README.md                  # Project documentation
```

---

## 🚀 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/AccuKnox-user-management-tests.git
cd AccuKnox-user-management-tests
```

### 2. Create and Activate Virtual Environment

**Windows (PowerShell / Command Prompt):**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Install Playwright Browsers
```bash
python -m playwright install chromium
```

---

## 🧪 Running the Tests

### Run All Tests (Headless)
```bash
pytest
```

### Run All Tests with Headed Browser (Watch execution)
```bash
pytest --headed
```

### Run Specific Test Suites
```bash
# Test Admin Navigation (TC01)
pytest Tests/test_admin_navigation.py

# Test Add User (TC02 & TC03)
pytest Tests/test_add_user.py

# Test Search & Filter (TC04 & TC05)
pytest Tests/test_search_user.py

# Test Edit User (TC06)
pytest Tests/test_edit_user.py

# Test Validate Updated User (TC07)
pytest Tests/test_validate_user.py

# Test Delete User (TC08 & TC09)
pytest Tests/test_delete_user.py

# Run Complete End-to-End Flow
pytest Tests/test_e2e_flow.py
```

### Generate HTML Test Report
```bash
pytest --html=report.html --self-contained-html
```

---

## 📋 Test Coverage Matrix

| Test ID | Module / Feature | Description | Automation File |
| :--- | :--- | :--- | :--- |
| **TC01** | Admin Module | Verify navigation to Admin Module and User Management page | `Tests/test_admin_navigation.py` |
| **TC02** | Add User | Verify adding a new System User with valid details | `Tests/test_add_user.py` |
| **TC03** | Form Validation | Verify mandatory fields and password mismatch validation | `Tests/test_add_user.py` |
| **TC04** | Search User | Verify searching for newly created user by Username | `Tests/test_search_user.py` |
| **TC05** | Filter Users | Verify searching users with Role and Status filters | `Tests/test_search_user.py` |
| **TC06** | Edit User | Verify editing User Role, Status, Username, and Password | `Tests/test_edit_user.py` |
| **TC07** | Validate Updates | Verify updated details persist across table grid and edit form | `Tests/test_validate_user.py` |
| **TC08** | Delete User | Verify user deletion with confirmation modal dialog | `Tests/test_delete_user.py` |
| **TC09** | Post-Deletion | Verify deleted user no longer appears in search results | `Tests/test_delete_user.py` |
| **TC10** | E2E Lifecycle | Full lifecycle E2E flow from creation to deletion | `Tests/test_e2e_flow.py` |
