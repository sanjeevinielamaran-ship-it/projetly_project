class HOME:
    projects="//i[@class='fa-folder-open fa-regular icon nav-icon']"

    def __init__(self,driver):
        self.driver = driver
    def Projects_link(self):
        self.driver.find_element('xpath', self.projects).click()
