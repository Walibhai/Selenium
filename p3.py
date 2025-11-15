#Create a Python list of websites:

#sites = ["https://www.google.com", "https://www.github.com", "https://www.wikipedia.org"]

#Write a loop that uses Selenium to open each site one by one and print their titles.


from selenium import webdriver
Websitelist=['https://www.google.com','https://www.github.com','https://www.wikipedia.org']



def open_site(web):
    driver=webdriver.Chrome()
    driver.get(web)
    print("Page Title:",driver.title)
    driver.quit()

for web in Websitelist:
     open_site(web)

