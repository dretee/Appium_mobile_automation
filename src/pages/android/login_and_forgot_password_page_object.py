from appium.webdriver.common.appiumby import AppiumBy
from src.helper.appiumdriver import Driver
from src.helper.app import App
from src.helper.app import ScreenWaiter


class LoginScreen(Driver):
    """
    Page object for Login, Forgot Password, and Reset Password flow.
    """

    # Login screen locators
    LOGIN_WELCOME_BACK_TEXT = (AppiumBy.ACCESSIBILITY_ID, "Welcome back")
    CONTINUE_WITH_EMAIL_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Continue with Email")
    EMAIL_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(0)')
    PASSWORD_FIELD = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(1)')
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, 'Sign in')
    FORGOT_PASSWORD = (AppiumBy.ACCESSIBILITY_ID, 'Forgot Password?')
    SIGN_UP_BUTTON = (AppiumBy.ACCESSIBILITY_ID, 'Sign up')

    # Error message login
    empty_email_xpath = (AppiumBy.XPATH, '//android.view.View[@content-desc="Email is required."]')
    empty_password_xpath = (AppiumBy.XPATH, '//android.view.View[@content-desc="field cannot be empty"]')
    invalid_email_xpath = (AppiumBy.XPATH, '//android.view.View[@content-desc="Invalid email"]')
    wrong_domain_error_xpath = (AppiumBy.XPATH, '//android.view.View[@content-desc="Only Gmail, Outlook, Yahoo or Hotmail addresses allowed"]')


    # Forgot Password screen locators
    PAGE_HEADER_TEXT =(AppiumBy.ACCESSIBILITY_ID, "Forgot Password")
    FORGOT_PASSWORD_PAGE_TEXT = (AppiumBy.ACCESSIBILITY_ID, "Please enter the email address below, you will receive a link to reset your password.")
    FORGOT_PASSWORD_EMAIL_INPUT = (AppiumBy.XPATH, '//android.widget.EditText')
    FORGOT_PASSWORD_EMAIL_BACK_BUTTON = (AppiumBy.XPATH, '//android.widget.ImageView')
    RESET_PASSWORD_BUTTON = (AppiumBy.ACCESSIBILITY_ID, 'Reset password')

    # Reset Code screen locators
    RESET_PASSWORD_CODE = (AppiumBy.XPATH, '//android.widget.EditText[1]')
    NEW_PASSWORD = (AppiumBy.XPATH, '//android.widget.EditText[2]')
    CONFIRM_PASSWORD = (AppiumBy.XPATH, '//android.widget.EditText[3]')
    RESET_CONFIRM_BUTTON = (AppiumBy.ACCESSIBILITY_ID, 'Submit')  # Replace with correct ID if needed

    #Login screen locators
    #Location locators
    ALLOW_LOCATION_ALWAYS_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button")
    ONLY_THIS_TIME_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "com.android.permissioncontroller:id/permission_allow_one_time_button")
    DO_NOT_ALLOW_BUTTON =(AppiumBy.ACCESSIBILITY_ID, "com.android.permissioncontroller:id/permission_deny_button")
    LOCATION_MODAL_TEXT = (AppiumBy.ACCESSIBILITY_ID, "com.android.permissioncontroller:id/permission_message")
    LOG_OUT_BUTTON_ID = (AppiumBy.ACCESSIBILITY_ID, "Log out")
    CONFIRM_BUTTON_ID = (AppiumBy.ACCESSIBILITY_ID, "Confirm")
    CANCEL_BUTTON_ID = (AppiumBy.ACCESSIBILITY_ID, "Cancel")



    #Homepage locators
    HOME_PAGE_HEADER_ID = (AppiumBy.ACCESSIBILITY_ID, "Find a match")
    BELL_ICON_XPATH = (AppiumBy.XPATH, '//android.widget.FrameLayout[@resource-id="android:id/content"]/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.view.View[1]/android.widget.ImageView')
    FOR_ALL_ID = (AppiumBy.ACCESSIBILITY_ID, "For You")
    FILTER_RESULT_ID = (AppiumBy.ACCESSIBILITY_ID, "Filter Result")
    PROFILE_ICON_ID = (AppiumBy.ACCESSIBILITY_ID, 'Profile Tab 4 of 4')
    SETTING_ICON_ID = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.ImageView").instance(0)')


    def __init__(self, driver):
        super().__init__()
        self.app = App(driver)
        self.loader = ScreenWaiter(driver)

    # Use your App helper class for actions

    # ===================== LOGIN ACTIONS =====================


    def enter_email(self, email):
        self.app.send_keys(self.EMAIL_FIELD, text=email)

    def enter_password(self, password):
        self.app.send_keys(self.PASSWORD_FIELD, text=password)

    def tap_login(self):
        self.app.click(self.LOGIN_BUTTON)

    def tap_email_field(self):
        self.app.tap(self.EMAIL_FIELD)

    def tap_password_field(self):
        self.app.tap(self.PASSWORD_FIELD)

    def login(self, email, password):
        self.tap_email_field()
        self.enter_email(email)
        self.tap_password_field()
        self.enter_password(password)
        self.tap_login()
        self.loader.wait_until_present(self.HOME_PAGE_HEADER_ID)

    def negative_login(self, negative_type, email, password):
        self.tap_email_field()
        self.enter_email(email)
        self.tap_password_field()
        self.enter_password(password)
        self.tap_login()
        if negative_type == "empty inputs":
            email_error_element = self.app.element(self.empty_email_xpath)
            email_error_text = email_error_element.get_attribute("contentDescription")
            assert email_error_text == "Email is required."
            password_error_element = self.app.element(self.empty_password_xpath)
            error_text = password_error_element.get_attribute("contentDescription")
            assert error_text == "field cannot be empty"
        elif negative_type == "invalid_email":
            email_error_element = self.app.element(self.invalid_email_xpath)
            email_error_text = email_error_element.get_attribute("contentDescription")
            assert email_error_text == "Invalid email"
        elif negative_type == "empty password":
            password_error_element = self.app.element(self.empty_password_xpath)
            error_text = password_error_element.get_attribute("contentDescription")
            assert error_text == "field cannot be empty"
        elif negative_type == "empty email":
            email_error_element = self.app.element(self.empty_email_xpath)
            email_error_text = email_error_element.get_attribute("contentDescription")
            assert email_error_text == "Email is required."
        elif negative_type == "wrong domain":
            email_error_element = self.app.element(self.wrong_domain_error_xpath)
            email_error_text = email_error_element.get_attribute("contentDescription")
            assert email_error_text == "Only Gmail, Outlook, Yahoo or Hotmail addresses allowed"
        else:
            self.loader.wait_until_present(self.LOGIN_WELCOME_BACK_TEXT)
            assert self.app.is_exist(self.LOGIN_WELCOME_BACK_TEXT), "User is not on the login page "


    def login_elements_exist(self):
        self.loader.wait_until_present(self.EMAIL_FIELD)
        assert self.app.is_exist(self.EMAIL_FIELD), "Email field not visible"
        assert self.app.is_exist(self.PASSWORD_FIELD), "Password field not visible"
        assert self.app.is_exist(self.LOGIN_BUTTON), "Login button not visible"


    # ===================== FORGOT PASSWORD FLOW =====================
    def tap_continue_with_email(self):
        self.loader.wait_until_present(self.CONTINUE_WITH_EMAIL_BUTTON)
        self.app.tap(self.CONTINUE_WITH_EMAIL_BUTTON)

    def go_to_forgot_password(self):
        self.app.tap(self.FORGOT_PASSWORD)

    def enter_forgot_password_email(self, email):
        self.app.send_keys(self.FORGOT_PASSWORD_EMAIL_INPUT, text = email)

    def tap_reset_button(self):
        self.app.tap(self.RESET_PASSWORD_BUTTON)

    def tap_back_to_login(self):
        self.app.tap(self.FORGOT_PASSWORD_EMAIL_BACK_BUTTON)

    def tap_password_email_field(self):
        self.app.tap(self.FORGOT_PASSWORD_EMAIL_INPUT)

    def verify_header_text_for_the_page(self):
        return self.app.is_text_visible("Forgot Password")

    def verify_page_text_is_correct(self) -> bool :
        return self.app.is_text_visible("Please enter the email address below, you will receive a link to reset your password.")

    def verify_email_field_is_present(self):
        return self.app.is_exist(self.FORGOT_PASSWORD_EMAIL_INPUT)

    def verify_reset_password_button_is_present(self):
        return self.app.is_exist(self.RESET_PASSWORD_BUTTON)

    # ===================== RESET PASSWORD FLOW =====================

    def enter_reset_code(self, code):
        self.app.send_keys(self.RESET_PASSWORD_CODE, code)

    def enter_new_password(self, new_password):
        self.app.send_keys(self.NEW_PASSWORD, new_password)

    def enter_confirm_password(self, confirm_password):
        self.app.send_keys(self.CONFIRM_PASSWORD, confirm_password)

    def submit_new_password(self):
        self.app.click(self.RESET_CONFIRM_BUTTON)

    def is_reset_button_enabled(self):
        """
        Checks if the Reset Password button is enabled
        """
        return self.driver.find_element(*self.RESET_PASSWORD_BUTTON).is_enabled()

    # ===================== FALLBACK TEXT CHECK =====================

    def is_text_in_page_source(self, text):
        """
        Use this if no locator is available — checks the entire screen XML for expected error message text.
        """
        return self.app.is_text_visible(text)

    # ===================== HOME SCREEN ELEMENT CHECK =====================

    def homepage_elements_exist(self):
        assert self.app.is_exist(self.HOME_PAGE_HEADER_ID), "Home page header 'Find a match' not visible"
        assert self.app.is_exist(self.BELL_ICON_XPATH), "Bell icon not visible"
        assert self.app.is_exist(self.FOR_ALL_ID), "'For You' section not visible"
        assert self.app.is_exist(self.FILTER_RESULT_ID), "'Filter Result' option not visible"

    def tap_on_profile_icon_and_setting(self):
        self.app.tap_by_coordinates(955, 2166) # tapping the profile icon
        self.app.tap_by_coordinates(982, 174)  # tapping the setting icon

    def scroll_and_tap_on_log_out(self):
        self.app.scroll_down()
        self.app.tap(self.LOG_OUT_BUTTON_ID)
        self.app.tap(self.CONFIRM_BUTTON_ID)


    #============================= LOCATION MODAL OPTIONS ================================
    def click_on_while_using_the_app_button(self):
        assert self.app.is_exist(self.ALLOW_LOCATION_ALWAYS_BUTTON), "Location button 'Allow location always button' not visible"
        self.app.tap(self.ALLOW_LOCATION_ALWAYS_BUTTON)
