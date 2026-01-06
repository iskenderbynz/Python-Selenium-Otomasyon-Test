import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from scenario_engine import ScenarioEngine
from ui_actions import UIActions

@pytest.fixture
def test_context():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://www.saucedemo.com/")

    ui = UIActions(driver)
    engine = ScenarioEngine(ui)

    yield engine, driver

    driver.quit()


@pytest.mark.parametrize(
    "scenario_name,steps",
    list(
        ScenarioEngine(None)
        .load_scenarios("login.scn")
        .items()
    )
)

def test_scenario(test_context, scenario_name, steps):
    engine, _ = test_context
    engine.run_steps(steps)
