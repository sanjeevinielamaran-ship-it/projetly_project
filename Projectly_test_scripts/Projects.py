class Project_page:
    demo_social = "// span[text() = '(Demo) SocialSpark Media Co.']"
    demo_influ='//*[@id="layout-wrapper"]/div/div[2]/app-account-layout/div/div[1]/app-subsidebar/div/div/div/div[2]/ul/li/div/span[2]'
    project_plan = "// span[text() = 'Project Plan']"

    def __init__(self,driver):
        self.driver = driver

    def demo(self):
        self.driver.find_element('xpath', self.demo_social).click()

    def demo_link(self):
        self.driver.find_element('xpath', self.demo_influ).click()
        
    def project(self):
        self.driver.find_element('xpath', self.project_plan).click()
