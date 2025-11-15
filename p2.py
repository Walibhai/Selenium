
#📝 Exercise 1:
#Write a Python function open_site(url) that takes a website URL and opens it in Selenium, prints the title, then closes the browser.

from selenium import webdriver
def open_site(url):
    driver=webdriver.Chrome()
    driver.get(url)
    print("Page Title:",driver.title)
    driver.quit()
open_site("https://www.google.com")
open_site("https://www.wikipedia.org")

    


   # from selenium import webdriver

def open_site(url):
    # Launch browser
    driver = webdriver.Chrome()
    
    # Open the given URL
    driver.get(url)
    
    # Print the page title
    print("Page Title:", driver.title)
    
    # Close the browser
    driver.quit()

# Test the function
open_site("https://www.google.com")
open_site("https://www.wikipedia.org")
