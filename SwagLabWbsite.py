from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
import time 
import logging

options = Options()
options.add_argument("--incognito")   # no saved password popup
driver = webdriver.Chrome(options=options)

driver.get("https://www.saucedemo.com/")

username_box=driver.find_element(By.XPATH, "//input[@name='user-name']").send_keys("standard_user")

password=driver.find_element(By.ID,"password").send_keys("secret_sauce")

login=driver.find_element(By.NAME,"login-button").click()

time.sleep(2)
Add_Backpack_tocart=driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()
Add_Bike_Light_tocart=driver.find_element(By.ID,"add-to-cart-sauce-labs-bike-light").click()

Add_Jacket_tocart=driver.find_element(By.ID,"add-to-cart-sauce-labs-fleece-jacket").click()

Go_toCart=driver.find_element(By.XPATH,"//a[@data-test='shopping-cart-link']").click()

Check_Out=driver.find_element(By.ID,"checkout").click()

time.sleep(2)
First_name=driver.find_element(By.ID,"first-name").send_keys("mahtab")
Last_name=driver.find_element(By.ID,"last-name").send_keys("alam")
Pincode=driver.find_element(By.ID,"postal-code").send_keys("12345")

ContinueToFinalCheckout=driver.find_element(By.ID,"continue").click()
time.sleep(2)
finishFinally=driver.find_element(By.ID,"finish").click()

time.sleep(2)
OrderStatus=driver.find_element(By.XPATH,"//span[@data-test='title']").text
print(f"Order status:{OrderStatus}")
assert "Complete" in OrderStatus

assert "Checkout: Complete!"==OrderStatus

Message=driver.find_element(By.XPATH,"//h2[@data-test='complete-header']").text
print(f"Message given:{Message}")

assert "Thank" in Message

assert "Thank you for your order!" ==Message

GoToHome=driver.find_element(By.ID,"back-to-products").click()





#alert = driver.switch_to.alert 
#alert.accept()

time.sleep(10)
driver.close()
