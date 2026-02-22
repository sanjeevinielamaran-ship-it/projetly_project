def test_case_18():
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
    A=project_plan_page(driver)
    try:
        for r in range(1,4):
            for c in range(1,2):
                A.add_new_task()
                # task=read_data(r'C:\Users\ADMIN\Documents\Task_name.xlsx','Sheet1',r,c)
                task = 'FfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwguFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwguFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwguFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwguFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwgFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwguFfffhgsfduygsikqskquffffffffffffffffffffJHDGSAGDKSBISJZLOAKQPQWffffffffffffffffhgfdqwuksqISYQ8E73287EYIffffffffffffffffffffffffffffffffffffNVCJSBK,NXLKfffffffffffffffffffffffffffffffffhdsfsvyewwguwgu'
                A.task_name(task)
                time.sleep(2)
                driver.save_screenshot('test18.png')
                break
            break
    finally:
        raise ValueError('Task name should not be more than 500 characters')
    driver.close()
