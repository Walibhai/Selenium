from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import logging

driver=webdriver.Chrome()

driver.get("https://www.amazon.in/")

#time.sleep(10)  # Let the user actually see something!

#search_input_box=
driver.find_element(By.ID,"twotabsearchtextbox").send_keys("Iphone 14 pro max")
driver.find_element(By.ID, "nav-search-submit-button").click()

time.sleep(5)