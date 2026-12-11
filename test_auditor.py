import unittest
from datetime import date
from auditor import get_departed_employees, audit_accounts

class TestDepartedEmployees(unittest.TestCase):

    def test_identify_departed_employees(self):
        actual_departed_employees = get_departed_employees("tests/fixtures/test_staff_roster.csv", date(2026, 12, 11))

        expected_departed_employees = {'1': '01/01/2026', '5': '10/31/2026'}
        
        self.assertEqual(actual_departed_employees, expected_departed_employees)

class TestAuditAccounts(unittest.TestCase):

    def test_detect_unauthorized_accounts(self):
         departed_employees = {'1': '01/01/2026', '5': '10/31/2026'}

         actual_flagged_accounts = audit_accounts("tests/fixtures/test_accounts.csv", departed_employees)

         expected_flagged_accounts = [{"finding_type": "Departed employee with active account", "employee_id": '1', "user_name": "jdoe", "end_date": "01/01/2026", "account_status": "Y"},
                                      {"finding_type": "Departed employee with active account", "employee_id": '1', "user_name": "jdoe_secondary", "end_date": "01/01/2026", "account_status": "Y"}]

         self.assertEqual(actual_flagged_accounts, expected_flagged_accounts)

    def test_no_departed_employees(self):
        departed_employees = {}

        actual_flagged_accounts = audit_accounts("tests/fixtures/test_accounts.csv", departed_employees)

        expected_flagged_accounts = []

        self.assertEqual(actual_flagged_accounts, expected_flagged_accounts)

    def test_departed_employee_with_inactive_account(self):
        departed_employees = {'5': '10/31/2026'}

        actual_flagged_accounts = audit_accounts("tests/fixtures/test_accounts.csv", departed_employees)
        
        expected_flagged_accounts = []
        
        self.assertEqual(actual_flagged_accounts, expected_flagged_accounts)


if __name__ == "__main__":
    unittest.main()