import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
import time
from concurrent.futures import ThreadPoolExecutor

USERNAME = "mdurgaprasad214"
ACCESS_KEY = "LT_Dxiz7t66wfJCoM2x5ccFmxlkhOACJhJG4Pzfihr7PhpEbnT"
GRID_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub.lambdatest.com/wd/hub"

capabilities_list = [
    {
        "build": "Selenium 101 Python",
        "name": "Scenario Tests - Chrome",
        "platformName": "Windows 10",
        "browserName": "Chrome",
        "browserVersion": "latest",
        "selenium_version": "4.21.0",
        "video": True,
        "network": True,
        "console": True,
        "visual": True
    },
    {
        "build": "Selenium 101 Python",
        "name": "Scenario Tests - Safari",
        "platformName": "macOS Catalina",
        "browserName": "Safari",
        "browserVersion": "latest",
        "selenium_version": "4.21.0",
        "video": True,
        "network": True,
        "console": True,
        "visual": True
    }
]

class Selenium101Tests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Remote(
            command_executor=GRID_URL,
            desired_capabilities=self.capabilities
        )
        self.driver.maximize_window()

    def test_scenario1_simple_form(self):
        driver = self.driver
        driver.get("https://www.lambdatest.com/selenium-playground")
        driver.find_element(By.LINK_TEXT, "Simple Form Demo").click()
        self.assertIn("simple-form-demo", driver.current_url)
        msg = "Welcome to LambdaTest"
        driver.find_element(By.ID, "user-message").send_keys(msg)
        driver.find_element(By.ID, "showInput").click()
        output = driver.find_element(By.ID, "message").text
        self.assertEqual(msg, output)

    def test_scenario2_slider(self):
        driver = self.driver
        driver.get("https://www.lambdatest.com/selenium-playground")
        driver.find_element(By.LINK_TEXT, "Drag & Drop Sliders").click()
        slider = driver.find_element(By.XPATH, "//input[@value='15']")
        range_val = driver.find_element(By.ID, "range")
        ActionChains(driver).click_and_hold(slider).move_by_offset(215, 0).release().perform()
        time.sleep(1)
        self.assertEqual("95", range_val.text)

    def test_scenario3_input_form(self):
        driver = self.driver
        driver.get("https://www.lambdatest.com/selenium-playground")
        driver.find_element(By.LINK_TEXT, "Input Form Submit").click()
        driver.find_element(By.XPATH, "//button[text()='Submit']").click()
        driver.find_element(By.NAME, "name").send_keys("John Doe")
        driver.find_element(By.NAME, "email").send_keys("john@example.com")
        driver.find_element(By.NAME, "company").send_keys("LambdaTest")
        Select(driver.find_element(By.NAME, "country")).select_by_visible_text("United States")
        driver.find_element(By.NAME, "city").send_keys("New York")
        driver.find_element(By.NAME, "address_line1").send_keys("123 Street")
        driver.find_element(By.NAME, "address_line2").send_keys("Suite 100")
        driver.find_element(By.NAME, "state").send_keys("NY")
        driver.find_element(By.NAME, "zip").send_keys("10001")
        driver.find_element(By.XPATH, "//button[text()='Submit']").click()
        success_msg = driver.find_element(By.CSS_SELECTOR, ".success-msg").text
        self.assertIn("Thanks for contacting us", success_msg)

    def tearDown(self):
        self.driver.quit()


def run_tests(capabilities):
    class CustomTest(Selenium101Tests):
        capabilities = capabilities
    suite = unittest.TestLoader().loadTestsFromTestCase(CustomTest)
    unittest.TextTestRunner().run(suite)


if _name_ == "_main_":
    with ThreadPoolExecutor() as executor:
        executor.map(run_tests, capabilities_list)