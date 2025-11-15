'''
Create a Browser class with methods:

open_url(url) → opens the site

get_title() → prints the title

close_browser() → closes the browser
'''
from selenium import webdriver

class Browser:
    def __init__(self):
        # Launch browser when object is created
        self.driver = webdriver.Chrome()

    def open_url(self, url):
        self.driver.get(url)

    def get_title(self):
        print("Page Title:", self.driver.title)

    def close_browser(self):
        self.driver.quit()


# -------- Testing the Browser class --------
# Create an object
browser = Browser()

# Open Google
browser.open_url("https://www.google.com")
browser.get_title()

# Open Wikipedia
browser.open_url("https://www.wikipedia.org")
browser.get_title()

# Close browser
browser.close_browser()

'''
Explanation:

__init__ → runs automatically when you create a Browser object, launching Chrome.

open_url(url) → opens any site.

get_title() → prints current page title.

close_browser() → quits browser at the end.

'''