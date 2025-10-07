from appium.webdriver.common.appiumby import AppiumBy
from src.helper.appiumdriver import Driver
from src.helper.app import App
from src.helper.app import ScreenWaiter

class SignupScreen(Driver):
    """
    Page object for Login, Forgot Password, and Reset Password flow.
    """
    SIGNUP_ID = (AppiumBy.ACCESSIBILITY_ID, "Sign Up")

    # ----------- FIRST BIO DATA PAGE ELEMENTS ----------------

    EMAIL_FIELD_TEXT_ID = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().description("Enter your email?")')
    EMAIL_FIELD_SECOND_TEXT_XPATH = (AppiumBy.XPATH, '//android.view.View[@content-desc="Please provide your email address"]')
    EMAIL_FIELD_ANDROID_UIAUTOMATOR = ( AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(0)')

    FULL_NAME_TEXT_ID = ( AppiumBy.ACCESSIBILITY_ID, 'Your full name?')
    FULL_NAME_TEXT_SECOND_ID = (AppiumBy.ACCESSIBILITY_ID, 'Please put your first name and surname')
    FULL_NAME_FIELD_XPATH = (AppiumBy.XPATH, '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.view.View/android.widget.EditText[2]')
    FULL_NAME_ERROR_ID = (AppiumBy.ACCESSIBILITY_ID,"Username must be at least 3 characters")

    USERNAME_TEXT_ID = (AppiumBy.ACCESSIBILITY_ID, "A unique username?")
    USERNAME_FIELD_SECOND_TEXT_ID = (AppiumBy.ACCESSIBILITY_ID, "Choose a username that reflects your personality")
    USERNAME_FIELD_ANDROID_UIAUTOMATOR = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(2)')
    USERNAME_ERROR_MESSAGE_ID =(AppiumBy.ACCESSIBILITY_ID, 'Username must be at least 3 characters')

    PROCEED_BUTTON_ID = (AppiumBy.ACCESSIBILITY_ID, 'Proceed')

    # ----------- AGREEMENT PAGE ELEMENTS ----------------
    AGREEMENT_TITLE_ID = (AppiumBy.ACCESSIBILITY_ID, "End-user License Agreement")
    TERMS_AND_CONDITIONS_BUTTON = (AppiumBy.XPATH, '//android.view.View[@content-desc="Terms and Conditions"]')
    PRIVACY_POLICY_BUTTON = (AppiumBy.XPATH, '//android.view.View[@content-desc=" Privacy Policy"]')
    EULA_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "EULA")
    CHECKBOX_BUTTON_XPATH = (AppiumBy.XPATH, '//android.widget.CheckBox')
    CONTINUE_BUTTON_XPATH = (AppiumBy.XPATH, '//android.widget.Button[@content-desc="Continue"]')

    # ----------- SECOND BIO DATA PAGE ELEMENTS ----------------
    PASSWORD_FIELD_XPATH = (AppiumBy.XPATH, "//android.widget.EditText")
    PASSWORD_EYE_BUTTON_XPATH = (AppiumBy.XPATH, "//android.widget.EditText/android.widget.Button")
    CHECKBOX_XPATH = (AppiumBy.XPATH, '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.view.View/android.view.View[8]/android.view.View[1]')

    GENDER_FIELD_ID = (AppiumBy.ACCESSIBILITY_ID, "Select a gender")
    MALE_OPTION_ID = (AppiumBy.ACCESSIBILITY_ID,"Male")
    FEMALE_OPTION_ID = (AppiumBy.ACCESSIBILITY_ID, "Female")
    DOB_DONE_BUTTON_ID = (AppiumBy.XPATH, '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View[2]/android.view.View[2]/android.view.View/android.view.View/android.view.View[3]')


    def __init__(self, driver):
        super().__init__()
        self.app = App(driver)
        self.loader = ScreenWaiter(driver)

    # Use your App helper class for actions

    @staticmethod
    def month_option(month: str):
            """Return locator for a given month"""
            return AppiumBy.ACCESSIBILITY_ID, f"{month}"

    @staticmethod
    def year_option(year: str):
            """Return locator for a given year"""
            return AppiumBy.ACCESSIBILITY_ID, f"{year}"

    @staticmethod
    def day_option(day: str):
            """Return locator for a given day"""
            return AppiumBy.ACCESSIBILITY_ID, f"{day}"


        # -------------- Page Actions ----------------------

    def tap_signup_link(self):
        self.app.tap(self.SIGNUP_ID)

    def tap_email_field(self):
        self.app.tap(self.EMAIL_FIELD_ANDROID_UIAUTOMATOR)

    def tap_full_name_field(self):
        self.loader.wait_until_clickable(self.FULL_NAME_FIELD_XPATH)
        self.app.tap(self.FULL_NAME_FIELD_XPATH)

    def tap_user_name_field(self):
        self.loader.wait_until_clickable(self.USERNAME_FIELD_ANDROID_UIAUTOMATOR)
        self.app.tap(self.USERNAME_FIELD_ANDROID_UIAUTOMATOR)

    def enter_email(self, email):
        self.app.send_keys(self.EMAIL_FIELD_ANDROID_UIAUTOMATOR, text=email)

    def enter_full_name(self, full_name):
        self.app.send_keys(self.FULL_NAME_FIELD_XPATH, text=full_name)

    def enter_user_name(self, user_name):
        self.app.send_keys(self.USERNAME_FIELD_ANDROID_UIAUTOMATOR, text=user_name)

    def tap_proceed_button(self):
        self.app.click(self.PROCEED_BUTTON_ID)

    def signup_first_page_inputs(self, email, full_name, username):
        self.tap_email_field()
        self.enter_email(email)
        self.app.send_text_by_coordinates(169,895, full_name)
        self.tap_user_name_field()
        self.enter_user_name(username)
        self.app.back()
        self.app.tap_by_coordinates(562,1581) # tap on the proceed button


    def assert_navigation_to_first_form(self):
    # check for the following title of the page, check box, inactive button and other links
        assert self.app.is_exist(self.EMAIL_FIELD_ANDROID_UIAUTOMATOR), "Email is not visible"
        assert self.app.is_exist(self.FULL_NAME_FIELD_XPATH), "full name is not visible"
        assert self.app.is_exist(self.USERNAME_FIELD_ANDROID_UIAUTOMATOR), "Username is not visible"
        assert self.app.is_exist(self.PROCEED_BUTTON_ID), "Proceed button is not visible"

    def assert_text_on_signup_first_form(self):
        # check for the following title of the page, check box, inactive button and other links
        self.loader.wait_until_present(self.EMAIL_FIELD_TEXT_ID)
        email_error_element = self.app.element(self.EMAIL_FIELD_TEXT_ID)
        email_error_text = email_error_element.get_attribute("contentDescription")
        assert email_error_text == "Enter your email?"


    def assert_navigation_to_agreement_form(self):
    # check for the following title of the page, check box, inactive button and other links
        assert self.app.is_exist(self.AGREEMENT_TITLE_ID), "Agreement title is not visible"
        assert self.app.is_exist(self.EULA_BUTTON), "EULA is not visible"
        assert self.app.is_exist(self.CHECKBOX_BUTTON_XPATH), "Checkbox is not visible"
        assert self.app.is_exist(self.TERMS_AND_CONDITIONS_BUTTON), "Terms and conditions is not visible"
        assert self.app.is_exist(self.PRIVACY_POLICY_BUTTON), "Privacy policy is not visible"
        assert self.app.is_exist(self.CONTINUE_BUTTON_XPATH), "Continue button is not visible"


    def tap_continue_button(self):
        # tap on the checkbox and tap on the proceed button
        self.app.tap_by_coordinates(82,1987)  # tapping on the checkbox
        self.app.tap(self.CONTINUE_BUTTON_XPATH)   #tapping on the continue button


    def is_the_proceed_button_active(self):
        """
                Checks if the Proceed button is enabled
                """
        return self.driver.find_element(*self.PROCEED_BUTTON_ID).is_enabled()



    def signup_element_exists_on_second_page(self):
        #check for the text and the elements
        assert self.app.is_exist(self.PASSWORD_FIELD_XPATH), "Password field is not visible"
        assert self.app.is_exist(self.GENDER_FIELD_ID), "Gender field is not visible"
        assert self.app.is_exist(self.DOB_DONE_BUTTON_ID), "DOB field is not visible"


    def input_gender(self, gender):
        self.app.tap(self.GENDER_FIELD_ID)
        if gender == "Male":
            self.app.tap(self.MALE_OPTION_ID)
        elif gender == "Female":
            self.app.tap(self.FEMALE_OPTION_ID)

    def input_valid_password(self, password):
        self.app.send_keys(self.PASSWORD_FIELD_XPATH, text=password)


    def tap_terms_and_conditions(self):
        """Tap the 'Terms and Conditions' button."""
        self.app.tap(self.TERMS_AND_CONDITIONS_BUTTON)
        return self.app.is_text_visible("Terms and Conditions")

    def tap_privacy_policy(self):
        """Tap the 'Privacy Policy' button."""
        self.app.tap(self.PRIVACY_POLICY_BUTTON)
        return self.app.is_text_visible("Privacy Policy")

    def input_dob(self):
        "Tap and select date of birth for the user"
        self.app.tap(self.DOB_FIELD_ID)
        self.app.tap(self.DOB_MONTH_ID)
        self.app.tap(self.DOB_DAY_ID)
        self.app.tap(self.DOB_YEAR)
        self.app.tap(self.DOB_DONE_BUTTON_ID)



