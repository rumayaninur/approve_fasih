import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Ganti dengan link DATA survei yg mau diapprove
LINK_DATA = "https://fasih-sm.bps.go.id/survey-collection/collect/xxxx"

# Initialize Driver
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

def auto_approve():
    while True:
        try:
            main_window = driver.current_window_handle
            
            print("\n--- New Loop ---")

            # Filter yg sudah diapprove pengawas
            print("Filtering 'APPROVED BY Pengawas'...")
            filter_xpath = "//button[contains(., 'APPROVED BY Pengawas')]"
            filter_btn = wait.until(EC.element_to_be_clickable((By.XPATH, filter_xpath)))
            driver.execute_script("arguments[0].click();", filter_btn)
            time.sleep(2)

            # Click link per baris
            print("Searching for 'APPROVED BY Pengawas'...")
            td_xpath = "//td[normalize-space()='APPROVED BY Pengawas']"
            link_xpath = f"{td_xpath}/ancestor::tr//a[contains(@class, 'text-primary')]"
            
            try:
                target_link = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, link_xpath))
                )
            except Exception:
                print("\n[INFO] No table appeared: No 'APPROVED BY Pengawas' items found.")
                driver.quit()
                return
            
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target_link)
            time.sleep(1)
            target_link.click()
            print("Link clicked! Opening tab...")

            wait.until(lambda d: len(d.window_handles) > 1)
            driver.switch_to.window(driver.window_handles[-1])
            print(f"Switched to tab: {driver.title}")

            # Click review
            print("Clicking Review...")
            review_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'Review')]")))
            driver.execute_script("arguments[0].click();", review_btn)

           # Click approve
            approve_btn = wait.until(EC.presence_of_element_located((By.ID, "buttonApprove")))
            time.sleep(8) 
            print("Clicking Approve...")

            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", approve_btn)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", approve_btn)

            # Click ya
            print("Confirmed 'Ya'.")
            ya_btn = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Ya')]")))
            time.sleep(0.5) 
            driver.execute_script("arguments[0].click();", ya_btn)

            # Click ok
            print("Confirmed 'OK'.")
            ok_btn = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='OK']")))
            time.sleep(0.5)
            driver.execute_script("arguments[0].click();", ok_btn)

            # Balik ke awal lagi
            print("Closing tab and returning to main list.")
            driver.close()
            driver.switch_to.window(main_window)
            time.sleep(1)

        except Exception as e:
            print(f"Stopped: {str(e)[:100]}")
            # Ensure we are back on main window if tab didn't close
            if len(driver.window_handles) > 1:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
            
            retry = input("Try again? (y/n): ")
            if retry.lower() != 'y': break

def main():
    driver.get("https://fasih-sm.bps.go.id/") 
    
    input("\nLakukan login secara manual. Jika sudah tekan ENTER")

    print("Redirecting to your link...")
    driver.get(LINK_DATA)
    time.sleep(3) 
    
    auto_approve()

if __name__ == "__main__":
    main()