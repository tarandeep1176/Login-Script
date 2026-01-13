from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
def setup():
    driver.get("https://practicetestautomation.com/practice-test-login/")

def positive_testcase():
    setup()
    driver.find_element(By.ID,"username").send_keys("student")
    driver.find_element(By.NAME,"password").send_keys("Password123")
    driver.find_element(By.CLASS_NAME,"btn").click()
    WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.CLASS_NAME,"post-title")))
    pageTitle = driver.title
    if(pageTitle):
        driver.save_screenshot("dashboard.png")
    print(pageTitle)

def negative_testcase1():
    setup()
    driver.find_element(By.ID,"username").send_keys("studnt")
    driver.find_element(By.NAME,"password").send_keys("Password123")
    driver.find_element(By.CLASS_NAME,"btn").click()
    error = WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, "error")))
    assert error.text == "Your username is invalid!"
    driver.save_screenshot("viewport_screenshot.png")

def negative_testcase2():
    setup()
    driver.find_element(By.ID,"username").send_keys("student")
    driver.find_element(By.NAME,"password").send_keys("Passord123")
    driver.find_element(By.CLASS_NAME,"btn").click()
    error = WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, "error")))
    assert error.text == "Your password is invalid!"
    driver.save_screenshot("invalid_password.png")

positive_testcase()
negative_testcase1()
negative_testcase2()
driver.close()
