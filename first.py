from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time 
import logging

# Set up logging
#logging.basicConfig(level=logging.INFO)
#logger = logging.getLogger(__name__)
#print("starting  script!")
driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")

#time.sleep(10)  # Let the user actually see something!

search_input_box=driver.find_element(By.ID, "twotabsearchtextbox")

search_input_box.send_keys("Iphone 14 pro max")

search_btn=driver.find_element(By.ID, "nav-search-submit-button")

search_btn.click()
#if elem.is_displayed() and elem.is_enabled():


#time.sleep(5)