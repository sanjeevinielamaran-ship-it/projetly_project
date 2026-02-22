import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




class project_plan_page:
    Add_New= '//*[@id="layout-wrapper"]/div/div[2]/app-account-layout/div/div[2]/app-project-plan/div/section[2]/div/div[1]/div[2]/div/button'
    Task_Title = "// h1[ @ placeholder = 'Add task title']"
    Due_Date = "// span[text() = 'Select Date']"
    # date = '//*[@id="pn_id_22_panel"]/div/div/div[2]/table/tbody/tr[3]/td[3]'
    cancel="/html/body/ngb-modal-window/div/div/app-add-task/div/div/div[1]/div[3]/button"
    sort_by =" // div[ @class ='status-btn popover-btn border pj-br-4 bg-body-secondary d-flex align-items-center pj-gap-8 pj-fw-500']"
    Milestone= "// div[@ data-testid='div_Milestone']"
    Filters= "// button[@ data-testid='btn_toggleFilter']"
    select_att='//*[@id="layout-wrapper"]/div/div[2]/app-account-layout/div/div[2]/app-project-plan/div/section[2]/div/app-common-filter/div/div[1]/div'
    task_status="//span[@data-testid='btnView-Task Status']"
    select_cond="//span[@data-testid='sp_add_select_condition']"
    is_option="//span[@data-testid='btnView-Is']"
    select_att_val='//input[@class="form-control ng-star-inserted"]'
    apply_btn='//button[@id="btnApply"]'
    
    discard='//button[@id="btnDiscard"]'
    Search= "// input[@ data-testid='input_searchPlan']"
    ele='//*[@id="7430923161790582785"]/div[1]/button/div'
    rename = '//*[@id="7430924872018038785"]/div[1]/button/div/div[2]/span'
    specific='//*[@id="7430924872018038785"]/div[1]/button/div/div[2]/span'
    kebab='//*[@id="7430961994494119937"]/div[1]/button/div/div[1]/div[2]/div/span'
    delete='//*[@id="7430961994494119937"]/div[1]/button/div/div[1]/div[2]/div/div/button[3]/span'
    confrm_del='//*[@id="delete-product"]'
    block='//*[@id="7430961994494119937"]/div[1]/button/div/div[1]/div[2]/div/span'
    milestone='//*[@id="layout-wrapper"]/div/div[2]/app-account-layout/div/div[2]/app-project-plan/div/section[2]/div/div[1]/div[1]/div[2]'
    content="//div[text()=' Content Creation ']"
    initial='//div[text()=" Initial Setup "]'
    notstart='//*[@id="7430929793618546689"]/div[1]/button/div/div[1]/div[1]/app-status/div/div'
    inprog='//*[@id="7430929793618546689"]/div[1]/button/div/div[1]/div[1]/app-status/div/div'
    complete='//span[@data-testid="sp-Completed"]'
    sortby='//*[@id="layout-wrapper"]/div/div[2]/app-account-layout/div/div[2]/app-project-plan/div/section[2]/div/div[1]/div[1]/div[1]/span'
    status='//span[text()=" Status "]'
    notstart2='//span[@data-testid="sp-Not Started"]'
    completed2='//*[@id="7430929793618546689"]/div[1]/button/div/div[1]/div[1]/app-status/div/div'
    search="//input[@data-testid='input_searchPlan']"
    notstart3='//div[@data-testid="div_Not Started"]'
    inprog3 = "//div[contains(@class,'popover-body')]//span[@data-testid='sp-In Progress']"
    statergy="//div[@data-testid='btn_milestone-Strategy Development']"
    notstart4='//*[@id="7430904106115403777"]/div[1]/button/div/div[1]/div[1]/app-status/div/div'
    inprog4 = "//div[contains(@class,'popover-body')]//span[@data-testid='sp-In Progress']"
    attach='//*[@id="7430922424679403521"]/div[1]/button/div/div[4]/div/div[2]/i'
    add_attach='//*[@id="ngb-nav-9-panel"]/div/div/div/app-file-upload/div/span'
    recent='//span[@data-testid="btnView-Recent Updated"]'
    due_date2='//*[@id="7430919161057906689"]/div[1]/button/div/div[2]/div/app-pj-datetime-picker/div/div/div'
    date="//table[contains(@class,'p-datepicker-calendar')]//td[@aria-label='18']"
    date2='//td[@aria-label="30" and @class="ng-tns-c1685646730-131 p-datepicker-other-month ng-star-inserted"]'
    prev_mon='//button[@aria-label="Previous Month"]'
    
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # def add_new_task(self):
    #     self.driver.find_element('xpath', self.Add_New).click()
    def add_new_task(self):
        wait = WebDriverWait(self.driver, 20)

        add_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, self.Add_New))
        )

        # Scroll into safe view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            add_btn
        )

        time.sleep(1)

        # JS click to bypass overlay
        self.driver.execute_script(
            "arguments[0].click();",
            add_btn
        )
    def task_name(self,T_name):
        self.driver.find_element('xpath',self.Task_Title).send_keys(T_name)
        return
    def date_picker(self):
        self.driver.find_element('xpath',self.Due_Date).click()
        time.sleep(3)
        self.driver.find_element('xpath',self.date).click()
    def Cancel_icon(self):
        self.driver.find_element('xpath',self.cancel).click()
    def scroll_specific(self,ele):
        #self.driver.execute_script("arguments[0].scrollIntoView();",ele)
        self.driver.execute_script("window.scrollBy(0,800)")
        time.sleep(2)
        self.driver.find_element('xpath',self.specific).click()
    def block_task(self):
        self.driver.find_element('xpath',self.block).click()
        time.sleep(3)
    def rename_text(self):
        self.driver.find_element('xpath',self.rename).clear()
        self.driver.find_element('xpath',self.rename).send_keys('New_task')
    def kebab_icon(self):
        self.driver.find_element('xpath',self.kebab).click()
        time.sleep(1)
    def delete_task(self):
        self.driver.find_element('xpath',self.delete).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.confrm_del).click()
    def Mile_drop(self):
        self.driver.find_element('xpath',self.milestone).click()
        time.sleep(2)
    def Statergy_dev(self):
        self.driver.find_element('xpath',self.statergy).click()
        time.sleep(2)
    def Content_Create(self):
        self.driver.find_element('xpath',self.content).click()
        time.sleep(2)
    def Initial_setup(self):
        self.driver.find_element('xpath',self.initial).click()
        time.sleep(2)
    def Not_started(self):
        self.driver.find_element('xpath',self.notstart).click()
        time.sleep(2)
    def Inprogress(self):
        self.driver.find_element('xpath',self.inprog).click()
        time.sleep(2)
    def Completed(self):
        self.driver.find_element('xpath',self.complete).click()
        time.sleep(2)
    def Sort_by(self):
        self.driver.find_element('xpath',self.sortby).click()
        time.sleep(2)
    def Status(self):
        self.driver.find_element('xpath',self.status).click()
        time.sleep(2)
    def Not_Started_2(self):
        self.driver.find_element('xpath',self.notstart2).click()
        time.sleep(2)
    def Completed_2(self):
        self.driver.find_element('xpath',self.completed2).click()
        time.sleep(2)
    def Filters_apply(self):
        self.driver.find_element('xpath',self.Filters).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.select_att).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.task_status).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.select_cond).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.is_option).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.select_att_val).send_keys('acc')
        time.sleep(5)
        self.driver.find_element('xpath',self.apply_btn).click()
        time.sleep(5)
        self.driver.find_element('xpath',self.discard).click()
        time.sleep(2)
    def Search_text(self,name):
        self.driver.find_element('xpath',self.search).send_keys(name)
        time.sleep(2)
    def Not_started_3(self):
        self.driver.find_element('xpath',self.notstart3).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.inprog3).click()
        time.sleep(2)
    def Not_started_4(self):
        self.driver.find_element('xpath',self.notstart4).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.inprog4).click()
        time.sleep(2)
    def Recent_Update(self):
        self.driver.find_element('xpath',self.recent).click()
        time.sleep(2)
    def Due_Date_2(self):
        self.driver.find_element('xpath',self.due_date2).click()
        time.sleep(2)
    def Date(self):
        self.driver.find_element('xpath', self.date).click()
        time.sleep(2)
    def Previous_Mon(self):
        self.driver.find_element('xpath',self.prev_mon).click()
        time.sleep(2)
        self.driver.find_element('xpath',self.date2).click()
        time.sleep(2)
        
    # def Add_Attachment(self,path):
    #     self.driver.find_element('xpath',self.attach).click()
    #     time.sleep(2)
    #     self.driver.find_element('xpath',self.add_attach).send_keys(path)
    #     time.sleep(2)
    def select_date(driver, year, month, day):
        """
        month = 0-based (Jan=0, Feb=1, Mar=2 ...)
        """
        xpath = f"//span[@data-date='{year}-{month}-{day}']"
        WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        ).click()
    def Add_Attachment(self, path):
        wait = WebDriverWait(self.driver, 20)

        # STEP 1: Click "Add Attachments" text/icon
        add_attach_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[normalize-space()='Add Attachments']")
            )
        )
        add_attach_btn.click()

        # STEP 2: Wait for file input to be CREATED in DOM
        file_input = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@type='file' and @multiple]")
            )
        )

        # STEP 3: Upload file
        file_input.send_keys(path)

        time.sleep(3)
    def rename_text(self, new_name="Updated_Task_Name"):
       # --------------------------------------------------
        # STEP 1: Click the span to activate edit mode
        # --------------------------------------------------
        span = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.rename))
        )
        span.click()

        # --------------------------------------------------
        # STEP 2: Wait for input box to appear
        # (Angular replaces span with input)
        # --------------------------------------------------
        input_box = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@type='text']")
            )
        )

        # --------------------------------------------------
        # STEP 3: Clear existing text safely
        # --------------------------------------------------
        input_box.send_keys(Keys.CONTROL, "a")
        input_box.send_keys(Keys.BACKSPACE)

        # --------------------------------------------------
        # STEP 4: Enter new text
        # --------------------------------------------------
        input_box.send_keys(new_name)

        # --------------------------------------------------
        # STEP 5: Save by pressing ENTER
        # --------------------------------------------------
        input_box.send_keys(Keys.ENTER)