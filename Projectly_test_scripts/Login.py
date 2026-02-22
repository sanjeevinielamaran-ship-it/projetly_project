class LOGIN:
    Email='//*[@id="email"]'
    Send_otp='/html/body/app-root/app-login/div/div/div/app-auth-form/div/div/div[2]/form/div[2]/div[1]/button'
    Continue='/html/body/app-root/app-login/div/div/div/app-auth-otp-form/div/div/div[2]/form/div[2]/button'
    choose_Acc="//div[@class='auth-account-card pj-box-shadow-2']"
    
    def __init__(self,driver):
        self.driver = driver
    def email_text(self,Email_id):
        self.driver.find_element('xpath', self.Email).send_keys(Email_id)
    def send_btn(self):
        self.driver.find_element('xpath', self.Send_otp).click()
    def continue_btn(self):
        self.driver.find_element('xpath', self.Continue).click()
    def Choose_btn(self):
        self.driver.find_element('xpath', self.choose_Acc).click()
    
