import time

import pytest

from pages.pim_page import PIMPage


@pytest.mark.usefixtures("driver", "login")
class TestAddEmployee:
    def test_add_employee_and_verify(self):
        pim=PIMPage(self.driver)
        first_name="TestFirstA1"
        last_name="TestLastA1"
        emp_id=pim.go_to_add_employee(first_name,last_name)
        time.sleep(3)
        pim.go_to_employee_list()
        time.sleep(3)
        pim.search_employee(emp_id)


