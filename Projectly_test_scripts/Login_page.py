import time
from selenium import webdriver
driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get(r'https://instance.test.projetly.io/auth/login')
driver.maximize_window()
driver.find_element('xpath','//*[@id="email"]').send_keys('sanjeevinifireflink@gmail.com')
time.sleep(2)
driver.find_element('xpath','/html/body/app-root/app-login/div/div/div/app-auth-form/div/div/div[2]/form/div[2]/div[1]/button').click()
time.sleep(30)

driver.find_element('xpath','/html/body/app-root/app-login/div/div/div/app-auth-otp-form/div/div/div[2]/form/div[2]/button').click()
driver.find_element('xpath',"//div[@class='auth-account-card pj-box-shadow-2']").click()

time.sleep(2)

time.sleep(20)