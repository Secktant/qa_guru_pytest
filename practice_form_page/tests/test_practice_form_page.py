import random
import time
from datetime import date, timedelta

import pytest

from practice_form_page.practice_form_page_object import PracticeFormPage


@pytest.fixture
def practice_form(driver):
    page = PracticeFormPage(driver)
    page.open()
    page.close_modal()
    return page


class TestPracticeFormPage:
    # Данные
    first_name = 'Enakin'
    last_name = 'Skywalker'
    valid_number = '1234567890'
    ALL_FIELDS_REQUIRED_ERROR_TEXT = "Please fill required fields and enter a valid 10-digit mobile number."
    VALID_PHONE_NUMBER = '1234567890'
    today = date.today()
    fixed_date = date(1997, 2, 28)
    random_days = random.randint(1, 10000)
    random_date = today - timedelta(days=random_days)

    def test_submit_with_all_fields_empty_shows_error(self, practice_form):
        actual_error_message = practice_form.submit_click().get_error_message()
        assert self.ALL_FIELDS_REQUIRED_ERROR_TEXT == actual_error_message

    def test_submit_with_required_fields_shows_result_modal(self, practice_form):
        practice_form.fill_first_name(self.first_name).fill_last_name(self.last_name).fill_user_number(self.valid_number)
        practice_form.select_gender("Male")
        modal = practice_form.submit_click().wait_for_result_modal()
        assert modal.is_displayed()

    @pytest.mark.parametrize("birth_day", [today, fixed_date, random_date])
    @pytest.mark.parametrize("gender", ["Female", "Male", "Other"])
    def test_submit_with_required_fields_shows_data_in_result_modal(self, practice_form, gender, birth_day):
        day = birth_day.strftime("%d")
        month = birth_day.strftime("%B")
        year = birth_day.strftime("%Y")
        practice_form.fill_first_name(self.first_name).fill_last_name(self.last_name).fill_user_number(self.valid_number)
        practice_form.select_gender(gender)
        practice_form.select_date_of_birth(day, month, year)
        practice_form.submit_click().wait_for_result_modal()
        actual_full_name = practice_form.get_result_value("Student Name")
        actual_phone = practice_form.get_result_value("Mobile")
        actual_gender = practice_form.get_result_value("Gender")
        actual_date_of_birth = practice_form.get_result_value("Date of Birth")
        expected_phone = self.VALID_PHONE_NUMBER
        expected_full_name = self.first_name + " " + self.last_name
        expected_gender = gender
        expected_date_of_birth = birth_day.strftime("%d %b %Y")
        assert actual_full_name == expected_full_name
        assert actual_phone == expected_phone
        assert actual_gender == expected_gender
        assert actual_date_of_birth == expected_date_of_birth
