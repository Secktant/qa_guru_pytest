from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait


class PracticeFormPage:
    URL = "https://qa-guru.github.io/one-page-form/automation-practice-form.html"

    # Локаторы
    FIRST_NAME_FIELD = (By.ID, "firstName")
    LAST_NAME_FIELD = (By.ID, "lastName")
    GENDER_RADIO_MALE = (By.ID, "gender-radio-1")
    GENDER_RADIO_FEMALE = (By.ID, "gender-radio-2")
    GENDER_RADIO_OTHER = (By.ID, "gender-radio-3")
    USER_NUMBER_FIELD = (By.ID, "userNumber")
    SUBMIT_BUTTON = (By.ID, "submit")
    RESULT_MODAL = (By.ID, "resultModal")
    RESULT_VALUE_BY_LABEL = "//tbody[@id='resultBody']//td[text()='{}']/following-sibling::td"
    CLOSE_MODAL_BUTTON = (By.ID, "closeModal")
    ERROR_MESSAGE = (By.ID, "formError")
    CLOSE_MODAL = (By.CSS_SELECTOR, "button[aria-label=\"Close\"]")
    DATE_OF_BIRTH_FIELD = (By.ID, "dateOfBirthInput")
    SELECT_YEAR_OF_BIRTH = (By.CSS_SELECTOR, "select.react-datepicker__year-select")
    SELECT_MONTH_OF_BIRTH = (By.CSS_SELECTOR, "select.react-datepicker__month-select")
    SELECT_DAY_OF_BIRTH = (By.CSS_SELECTOR,
                           "#datepickerDays span[data-day='{}']:not(.react-datepicker__day--outside-month)")
    MOBILE_FIELD = (By.ID, "userNumber")

    def __init__(self, driver):  # указываем явные ожидания
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open(self):
        self.driver.get(self.URL)
        return self

    def fill_first_name(self, first_name=None):
        if first_name is not None:
            self.wait.until(EC.element_to_be_clickable(self.FIRST_NAME_FIELD)).send_keys(first_name)
        return self

    def fill_last_name(self, last_name=None):
        if last_name is not None:
            self.wait.until(EC.element_to_be_clickable(self.LAST_NAME_FIELD)).send_keys(last_name)
        return self

    def fill_user_number(self, number=None):
        if number is not None:
            self.wait.until(EC.element_to_be_clickable(self.USER_NUMBER_FIELD)).send_keys(number)
        return self

    def submit_click(self):
        submit_button = self.wait.until((EC.element_to_be_clickable(self.SUBMIT_BUTTON)))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
        submit_button.click()
        return self

    def wait_for_result_modal(self):
        return self.wait.until(EC.visibility_of_element_located(self.RESULT_MODAL))

    def get_error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text

    def select_gender(self, gender):
        genders = {
            "male": self.GENDER_RADIO_MALE,
            "female": self.GENDER_RADIO_FEMALE,
            "other": self.GENDER_RADIO_OTHER,
        }
        locator = genders[gender.lower()]
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    def close_modal(self):
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_MODAL)).click()
        return self

    def select_date_of_birth(self, day, month, year):
        self.wait.until(EC.element_to_be_clickable(self.DATE_OF_BIRTH_FIELD)).click()
        year_element = self.wait.until(EC.visibility_of_element_located(self.SELECT_YEAR_OF_BIRTH))
        Select(year_element).select_by_value(year)
        month_element = self.wait.until(EC.visibility_of_element_located(self.SELECT_MONTH_OF_BIRTH))
        Select(month_element).select_by_visible_text(month)
        by, selector = self.SELECT_DAY_OF_BIRTH
        day_locator = (by, selector.format(day))
        self.wait.until(EC.element_to_be_clickable(day_locator)).click()
        return self

    def get_result_value(self, label):
        result_value_xpath = self.RESULT_VALUE_BY_LABEL.format(label)
        result_value_locator = (By.XPATH, result_value_xpath)
        return self.wait.until(EC.visibility_of_element_located(result_value_locator)).text
