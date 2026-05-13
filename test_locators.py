from selenium import webdriver
from selenium.webdriver.common.by import By
import time


menu_xpaths = {
    "Courses": "//p[contains(text(),'Courses')]",
    "LIVE Classes": "//*[contains(text(),'LIVE Classes')]",
    "Practice": "//*[contains(text(),'Practice')]",
    "Resources": "//*[contains(text(),'Resources')]",
    "Our Products": "//*[contains(text(),'Our Products')]",
    "Login": "//*[contains(text(),'Login')]",
    "Sign up": "//*[contains(text(),'Sign up')]"
}



# PART 3 : RELATIVE XPATH

def test_relative_xpath_validation():

    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    time.sleep(10)

    print("\n========== PART 3 : RELATIVE XPATH ==========\n")

    for item, xpath in menu_xpaths.items():

        print(f"\n----- MENU : {item} -----")

        try:

            # Main Element
            element = driver.find_element(By.XPATH, xpath)

            print("Main Element :", element.text)

            # Parent Element
            parent = element.find_element(By.XPATH,"./parent::*")

            print("Parent Element :", parent.tag_name)

            # First Child
            first_child = parent.find_element(By.XPATH,"./*[1]")

            print("First Child :", first_child.tag_name)

            # Second Following Sibling
            second_sibling = parent.find_elements(By.XPATH,"./following-sibling::*[2]")

            if len(second_sibling) > 0:

                print("Second Sibling :",second_sibling[0].tag_name)

            else:

                print("Second Sibling : NOT AVAILABLE")

            # Parent of href element
            href_element = driver.find_element(By.XPATH,"//a[@href]")

            print("Href Element :", href_element.tag_name)

            href_parent = href_element.find_element(By.XPATH,"./parent::*")

            print("Parent of href Element :",href_parent.tag_name)

        except Exception as e:

            print(f"{item} FAILED")

            print("Error :", e)

    time.sleep(5)
    driver.quit()



# PART 4 : XPATH AXES

def test_xpath_axes_validation():

    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    time.sleep(10)

    print("\n========== PART 4 : XPATH AXES ==========\n")

    for item, xpath in menu_xpaths.items():

        print(f"\n===== MENU : {item} =====")

        try:

            element = driver.find_element(By.XPATH, xpath)

            # Ancestors
            ancestors = element.find_elements(By.XPATH,"./ancestor::*")
            print("\nAncestor Elements :")
            for ancestor in ancestors:

                print("->", ancestor.tag_name)

            # Following Siblings
            following_siblings = element.find_elements(By.XPATH,"./parent::*/following-sibling::*")

            print("\nFollowing Sibling Elements :")

            for sibling in following_siblings:

                print("->", sibling.tag_name)

            # Preceding Elements
            preceding_elements = element.find_elements( By.XPATH,"./preceding::*")
            print("\nPreceding Elements :")
            for preceding in preceding_elements[:10]:

                print("->", preceding.tag_name)

        except Exception as e:
            print(f"{item} AXES FAILED")
            print("Error :", e)

    time.sleep(5)
    driver.quit()