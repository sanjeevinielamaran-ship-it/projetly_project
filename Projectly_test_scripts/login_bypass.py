# Source - https://stackoverflow.com/a/46361900
# Posted by Florent B., modified & fixed
# Retrieved 2026-02-20, License - CC BY-SA 4.0

import time
import json
from selenium import webdriver

driver = webdriver.Chrome()

# --------------------------------------------------
# STEP 1: OPEN BASE DOMAIN (NOT /auth/login)
# --------------------------------------------------
driver.get("https://instance.test.projetly.io")
time.sleep(3)

class LocalStorage:
    def __init__(self, driver):
        self.driver = driver

    def __len__(self):
        return self.driver.execute_script("return window.localStorage.length;")

    def items(self):
        return self.driver.execute_script("""
            var items = {};
            for (var i = 0; i < localStorage.length; i++) {
                var key = localStorage.key(i);
                items[key] = localStorage.getItem(key);
            }
            return items;
        """)

    def get(self, key):
        return self.driver.execute_script(
            "return window.localStorage.getItem(arguments[0]);", key
        )

    def set(self, key, value):
        if not isinstance(value, str):
            value = json.dumps(value)   # ✅ MUST be string
        self.driver.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);",
            key, value
        )

    def remove(self, key):
        self.driver.execute_script(
            "window.localStorage.removeItem(arguments[0]);", key
        )

    def clear(self):
        self.driver.execute_script("window.localStorage.clear();")

    def __getitem__(self, key):
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value

    def __setitem__(self, key, value):
        self.set(key, value)

    def __repr__(self):
        return self.items().__str__()

# --------------------------------------------------
# STEP 2: INIT LOCAL STORAGE
# --------------------------------------------------
storage = LocalStorage(driver)

# --------------------------------------------------
# STEP 3: SET ALL REQUIRED LOCAL STORAGE VALUES
# --------------------------------------------------

storage.set("stype", "7")
storage.set("udata", "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9")

storage.set("currentUser", {
    "user_id": "7429392163852521473",
    "profile_id": "7429392168915046401",
    "full_name": "Sanjeevini E",
    "email": "sanjeevinielamaran@gmail.com",
    "role_name": "Organization Admin"
})

storage.set("token",
"eyJ0eXAiOiJKV1QiLCJhbGciOiJFUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzcxNjY0NDg3LCJpYXQiOjE3NzE2NjA4ODcsInByb2pldGx5LmFpL2p0aSI6IjE4YzdiZTJhYWE4NzQxMDE5ODRiNGY3ZTBiMTNiZjc3IiwidV9pZCI6Ijc0MjkzOTIxNjM4NTI1MjE0NzMiLCJjdXN0b21fcGF5bG9hZCI6eyJ1X2lkIjoiNzQyOTM5MjE2Mzg1MjUyMTQ3MyIsImVtYWlsIjoic2FuamVldmluaWVsYW1hcmFuQGdtYWlsLmNvbSIsIm9yZyI6Ijc0MjkzOTIxMzQ0Mzc4Njc1MjEifX0.m9zYRncwp_xbRLWnnIGR_DAZ1vztC-obhUAKb7xBs8aFRFKXObzmmTJjxhizW-qME4jqI75TV396MyEg6MOFEA"
)

storage.set("refresh_token",
"eyJ0eXAiOiJKV1QiLCJhbGciOiJFUzI1NiJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3MjI2NTY4NywiaWF0IjoxNzcxNjYwODg3LCJwcm9qZXRseS5haS9qdGkiOiIwYjlhNjFjYmQzNTA0NTY1OWRlNmFlYTNiNTk5NmQxYyIsInVfaWQiOiI3NDI5MzkyMTYzODUyNTIxNDczIn0.qVfG8s9v07EVvLpoY9_ydyZVJR8H43rbXzLa6VP2mvuIqtEpRrNY0wT021NrgvAJvz-jSLEV9ZoP85QklW2RrA"
)

# --------------------------------------------------
# STEP 4: LOAD APP AGAIN → REDIRECT HAPPENS HERE
# --------------------------------------------------
driver.get("https://instance.test.projetly.io/welcome")
time.sleep(6)

# -------------------------------------------------# --------------------------------------------------
for k, v in storage.items().items():
    print(k, ":", v)