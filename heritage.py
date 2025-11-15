from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.heritageit.edu/")

time.sleep(3)

# Close popup
driver.find_element(By.XPATH, "//button[@type='button' and normalize-space()='Close']").click()
time.sleep(2)

# Click "Online Facilities"
driver.find_element(By.PARTIAL_LINK_TEXT, "Online Facilities").click()
time.sleep(3)

# Now you are on new page: https://www.heritageit.edu/OnlineFacilities.aspx
# Click "Student's Login"
driver.find_element(By.PARTIAL_LINK_TEXT, "Student's").click()
time.sleep(3)

# Now you are on: https://theheritage.ac.in/LoginStudent.aspx
# Enter Roll Number
driver.find_element(By.ID, "txtCollegeRollNo").send_keys("2263044")

time.sleep(5)
driver.quit()
