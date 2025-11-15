'''
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.youtube.com")

print("Page Title:", driver.title)

driver.quit()
'''

from selenium import webdriver   # Import webdriver module

# 1. Start Chrome browser
driver = webdriver.Chrome()

# 2. Open Google
driver.get("https://www.google.com")

# 3. Print page title
print("Page Title:", driver.title)

# 4. Find search box (Google search bar has name="q")
search_box = driver.find_element("name", "q")

# 5. Type in search query
search_box.send_keys("waliullah")

# 6. Submit the form (press Enter)
search_box.submit()

# 7. Close the browser
driver.quit()


