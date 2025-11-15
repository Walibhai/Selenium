from selenium import webdriver

driver = webdriver.Chrome()  # local ChromeDriver
driver.get("https://www.amazon.com/")
print(driver.title)
driver.quit()
