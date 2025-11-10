import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from scraper import scrape_el_pais_opinion
from selenium.common.exceptions import NoSuchElementException

# BrowserStack SDK manages driver initialization based on your browserstack.yml
options = ChromeOptions()
options.set_capability('sessionName', 'El Pais Scraper Test')

# The SDK overrides this Chrome() call automatically
driver = webdriver.Chrome(options=options)

try:
    scrape_el_pais_opinion(driver)
    driver.execute_script(
        'browserstack_executor: {"action": "setSessionStatus", "arguments": {"status":"passed", "reason": "Articles scraped successfully!"}}'
    )
except NoSuchElementException as err:
    message = f"Exception: {type(err).__name__} - {err.msg}"
    driver.execute_script(
        f'browserstack_executor: {json.dumps({"action": "setSessionStatus", "arguments": {"status": "failed", "reason": message}})}'
    )
except Exception as err:
    message = f"Exception: {type(err).__name__} - {getattr(err, "msg", str(err))}"
    driver.execute_script(
        f'browserstack_executor: {json.dumps({"action": "setSessionStatus", "arguments": {"status": "failed", "reason": message}})}'
    )
finally:
    driver.quit()
