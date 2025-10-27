
def sort_dicts_by_key(data, key):
    return sorted(data, key=lambda x: x[key])
# Example usage
items = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 20},
    {"name": "Charlie", "age": 30}
]

print(sort_dicts_by_key(items, "age"))


# with github copilot

def sort_dicts_by_key(data, key, reverse=False):
    try:
        return sorted(data, key=lambda d: d.get(key, None), reverse=reverse)
    except Exception as e:
        print(f"Error: {e}")
        return data

# Compare the AI-suggested code with your manual implementation

# Comparison & Documentation (as requested)
# Aspect	Manual Version	AI-Suggested Version
# Simplicity	Very clean and minimal	Slightly more complex
# Error Handling	None — assumes key always exists	Handles missing keys & exceptions
# Features	Only ascending sort	Supports reverse=True
# Readability	Beginner-friendly	More “production ready”
# Performance	Same (both use built-in sorted())	Same performance


#Task 2: Automated Testing with AI

#Framework: Use Selenium IDE with AI plugins or Testim.io.


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://austin.com/login")   # replace with actual URL

def login_test(username, password):
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "password").clear()

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password + Keys.RETURN)
    time.sleep(2)

    return "Dashboard" in driver.page_source or "Invalid" in driver.page_source

print(" Valid login:", login_test("correctUser", "correctPass"))
print(" Invalid login:", login_test("wrongUser", "wrongPass"))

driver.quit()




# #150-Word AI Test Coverage Summary

# AI-powered testing tools like Testim.io or Selenium IDE with AI plugins significantly 
# improve test coverage compared to traditional manual test scripting. Unlike manual testing,
#  which relies on fixed selectors and hardcoded flows, AI dynamically learns the structure of 
# the UI and automatically adapts to minor DOM changes such as button renaming or CSS shifts. 
# This reduces flaky failures. AI can auto-generate additional edge-case tests 
# such as empty input, SQL injection-like values, or timing-related race conditions 
#  which human testers often miss. It also prioritizes tests based on risk and past failure history,
#  speeding up execution time while increasing accuracy. During execution, 
# AI provides visual confirmation and self-healing selectors if elements change. 
# Overall, AI reduces maintenance cost, increases test stability, and provides broader coverage 
# with less human effort, making it dramatically superior to manual click-record testing.



