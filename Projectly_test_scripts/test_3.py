def test_case_3():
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
    time.sleep(2)
    wait = WebDriverWait(driver, 100)
    wait.until(
        lambda d: d.find_element(
            By.CSS_SELECTOR, "button.auth-submit-btn"
        ).is_enabled()
    )
    l.continue_btn()
    time.sleep(5)
    l.Choose_btn()
    time.sleep(5)
    h=HOME(driver)
    h.Projects_link()
    time.sleep(5)
    p=Project_page(driver)
    p.demo()
    p.demo_link()
    p.project()
    time.sleep(2)
    pp=project_plan_page(driver)
    ele = '//*[@id="7430923161790582785"]/div[1]/button/div'
    time.sleep(2)
    driver.execute_script("window.scrollBy(0,800)")
    pp.kebab_icon()
    pp.block_task()
    driver.save_screenshot('test3.png')







    time.sleep(5)
    driver.close()
