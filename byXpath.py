from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")

# Search box using XPath
driver.find_element(By.XPATH, "//input[@id='twotabsearchtextbox']").send_keys("Iphone 14 pro max")

# Click search button using XPath
driver.find_element(By.XPATH, "//input[@id='nav-search-submit-button']").click()

time.sleep(5)
driver.quit()
