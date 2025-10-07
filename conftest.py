import logging
import pytest
from ui_mobile_testings.src.helper.appiumdriver import Driver



@pytest.hookimpl
def pytest_addoption(parser):
    parser.addoption('--app', action='store', default="ios", help="Choose App: ios or android")
    parser.addoption('--device', action='store', default="emulator", help="Choose Device: simulator / emulator / real "
                                                                          "device")


@pytest.fixture(scope="session")
def app(request):
    return request.config.getoption("--app")


@pytest.fixture(scope="session")
def device(request):
    return request.config.getoption("--device")


@pytest.fixture(scope='session')
def get_logger():
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)
    ch = logging.FileHandler(r'app.log', mode='w')
    ch.setLevel(logging.DEBUG)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s: %(message)s', '%m/%d/%Y %I:%M:%S %p')
    ch.setFormatter(formatter)
    logger.addHandler(ch)
    return logger



"""@pytest.fixture(scope="function")
def setup(request):
   
    Pytest fixture to start and stop Appium driver.
    Captures screenshot if test fails.
   
    driver_obj = Driver()
    driver = driver_obj.start()

    # Attach driver_obj to test node so we can access it in teardown
    request.node.driver_obj = driver_obj

    yield driver  # Run the test here

    driver_obj.stop()

    # Reassign driver in case it was updated
    driver_obj.driver = driver

    # Take screenshot if the test failed
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.outcome == "failed":
        driver_obj.take_screenshot_on_failure(request)"""




def pytest_runtest_makereport(item, call):
    """
    Hook to set the test result on the request.node.
    Used to detect failure in fixture teardown.
    """
    if call.when == "call":
        report = pytest.TestReport.from_item_and_call(item, call)
        setattr(item, "rep_call", report)



def pytest_addoption(parser):
    parser.addoption(
        "--reuse-session",
        action="store_true",
        default=False,
        help="Reuse Appium driver session across tests"
    )

@pytest.fixture(scope="function")
def setup(request):
    reuse = request.config.getoption("--reuse-session")
    driver_obj = Driver()

    if reuse:
        # Reuse session
        if not hasattr(request.session, "driver_obj"):
            request.session.driver_obj = driver_obj
            request.session.driver = driver_obj.start()
        else:
            driver_obj = request.session.driver_obj

        driver = request.session.driver
        driver.launch_app()
    else:
        # Always start fresh
        driver = driver_obj.start()

    yield driver

    if reuse:
        driver.close_app()
    else:
        driver.quit()
