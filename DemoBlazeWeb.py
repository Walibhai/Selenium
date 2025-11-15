from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


#7,8 whenever explicit wait occur it will be written

import time 
import logging
import random
import string

def element_load_wait(locator, locator_type=By.XPATH, explicit_timeout=10):
        try:
            WebDriverWait(driver, explicit_timeout).until(
                EC.presence_of_element_located((locator_type, locator)))
        except Exception as e:
            print(f"Element: {locator} not found. Error: {e}")
            return None

options = Options()
options.add_argument("--incognito")   # no saved password popup
driver = webdriver.Chrome(options=options)

driver.get("https://demoblaze.com/")

SignuP=driver.find_element(By.ID,"signin2").click()

time.sleep(2)
length = 8
random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))


Username=driver.find_element(By.ID,"sign-username").send_keys(random_string)
password=driver.find_element(By.ID,"sign-password").send_keys(random_string+'x')

Username=random_string
password=random_string+'x'

#print(f"usename is:{Username}")
#print(f"password is:{password}")


SignuP_Button=driver.find_element(By.XPATH,"//button[@onclick='register()']").click()
time.sleep(2)
#driver.keys.enter()

# ✅ Wait for alert and accept

WebDriverWait(driver, 5).until(EC.alert_is_present())  # every 500 milisecond it will check
alert = driver.switch_to.alert   # switch to the alert 
alert.accept()                   # click OK

time.sleep(2)

Login=driver.find_element(By.ID,"login2").click()
time.sleep(2)

driver.find_element(By.ID,"loginusername").send_keys(Username)
driver.find_element(By.ID,"loginpassword").send_keys(password)

'''
driver.find_element(By.ID,"loginusername").send_keys(random_string+'z')
driver.find_element(By.ID,"loginpassword").send_keys(random_string+'y')


WebDriverWait(driver, 10).until(EC.visibility_of_element_located())  # every 500 milisecond it will check
# ✅ Capture alert text
alert_text = alert.text
print("Alert says:", alert_text)

# ✅ Assert alert contains expected text
assert "User does not exist" in alert_text, f"Unexpected alert: {alert_text}"

# ✅ Accept the alert
alert.accept()

'''



Login_Button=driver.find_element(By.XPATH,"//button[@onclick='logIn()']").click()

time.sleep(10)

phone=driver.find_element(By.ID,"itemc").click()

Samsung=driver.find_element(By.XPATH,"//a[@href='prod.html?idp_=1' and normalize-space(text())='Samsung galaxy s6']").click()

time.sleep(2)
AddingToCart_phone=driver.find_element(By.XPATH,"//a[@onclick='addToCart(1)']").click()

WebDriverWait(driver, 5).until(EC.alert_is_present())  # every 500 milisecond it will check
alert = driver.switch_to.alert   # switch to the alert 
alert.accept()


element_load_wait("cartur",By.ID,5)
GoToCart=driver.find_element(By.ID,"cartur").click()

element_load_wait("//button[@class='btn btn-success']")

Place_order=driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()

time.sleep(4)
#element_load_wait("name",By.ID,7) #jab tak name load nhi hoga tab tak retry karega till maximum 7 sec

driver.find_element(By.ID,"name").send_keys("abc")
driver.find_element(By.ID,"country").send_keys("abc")
driver.find_element(By.ID,"city").send_keys("abc")
driver.find_element(By.ID,"card").send_keys("abc")
driver.find_element(By.ID,"month").send_keys("abc")
driver.find_element(By.ID,"year").send_keys("abc")

element_load_wait("//button[@onclick='purchaseOrder()']",By.XPATH) # default By.Xpath is taken from function parameter

driver.find_element(By.XPATH,"//button[@onclick='purchaseOrder()']").click()


isConfirm_button_found=element_load_wait("//button[@class='confirm btn btn-lg btn-primary']") #jab tak confirm button show nhi hoga tab tak retry karega till maximum 10 sec
if isConfirm_button_found==None:
    print("Confirm Button is not found")
    #assert False


driver.find_element(By.XPATH,"//button[@class='confirm btn btn-lg btn-primary']").click()


#time.sleep(10)

driver.close()
