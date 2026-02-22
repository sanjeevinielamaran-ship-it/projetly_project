def test_case_25():
    try:
        import time
        from Login import LOGIN
        from Home import HOME
        from read_excel import read_data
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from Projects import Project_page
        from project_plan_page import project_plan_page
        from selenium import webdriver
        driver=webdriver.Chrome()
        driver.implicitly_wait(10)
        driver.get(r'https://instance.test.projetly.io/welcome')
        driver.maximize_window()
        time.sleep(3)
        l=LOGIN(driver)
        l.email_text('sanjeevinifireflink@gmail.com')
        l.send_btn()
        wait = WebDriverWait(driver, 100)
        wait.until(
            lambda d: d.find_element(
                By.CSS_SELECTOR, "button.auth-submit-btn"
            ).is_enabled()
        )
        l.continue_btn()
        driver.save_screenshot('test25.png')
        time.sleep(5)
    except:
        raise Exception('Invalid OTP')
    driver.close()