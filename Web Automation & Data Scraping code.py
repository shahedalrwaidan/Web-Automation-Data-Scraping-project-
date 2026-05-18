# Import webdriver
import json
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time 
# Create Chrome options (optional, but good for configurations)
options = uc.ChromeOptions()

# Create webdriver object (Selenium automatically handles the driver in the background)
driver = uc.Chrome(options=options)

try:
    # Open Google

    driver.get("https://www.google.com/")
    print("Successfully opened Google in Chrome!")
    # Maximize the browser window
    time.sleep(2)

    driver.maximize_window()

    # Wait for 3 seconds to ensure the page is loaded
    time.sleep(3)
    # Switch back to the main content
    driver.switch_to.default_content()
      # Locate the search icon element using XPath
    searchIcon = driver.find_element(By.XPATH, "//span[@class='PD3zdc L0nkUd z1asCe']")

    # Wait for 3 seconds before interacting with the search input
    time.sleep(1)

    # Locate the input field for search text using XPath
    enterText = driver.find_element(By.XPATH, "//textarea[@aria-label='بحث']")
   
    # Enter the search query "Data Structure" into the input field
    enterText.send_keys("Data Structure")
    time.sleep(1)

    # Send the RETURN key to submit the search query
    enterText.send_keys(Keys.RETURN)

    time.sleep(20)
    # COMPLEXITY STEP: Wait until the search results container actually loads
    #wait.until(EC.presence_of_element_located((By.ID, "search")))

    # COMPLEXITY STEP: Scrape the titles and links dynamically
    # OPTIMIZED STEP: Look for ANY hyperlink tag 'a' that contains an 'h3' heading
    search_results = driver.find_elements(By.XPATH, "//a[.//h3]")
    
    results = []
    for anchor in search_results:
        try:
            # Safely grab the text inside the h3
            title = anchor.find_element(By.XPATH, ".//h3").text
            # Grab the link directly from the anchor tag itself
            link = anchor.get_attribute("href")
            
            # Filter out empty elements or internal Google links
            if title and link and "google.com" not in link:
                results.append({"title": title, "url": link})
        except Exception:
            continue # Skip if an individual card fails to parse

    # Save the data to your exact file path using a raw string 'r' to prevent syntax errors
    file_path = r"C:\Users\ShahedAlRuwaidan\OneDrive - Cyborg Automation\Desktop\python automation\google_results.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
        
    print(f"Successfully scraped and saved {len(results)} results to JSON!")
except Exception as e:
    print(f"An error occurred: {e}")

    
finally:
    print("Done")
    # Close the browser cleanly
    driver.quit()