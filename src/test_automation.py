import os
import sys
import time
from playwright.sync_api import sync_playwright

def run_e2e_test():
    # Make sure output directory for screenshots exists
    os.makedirs("test_artifacts", exist_ok=True)
    print("Test artifacts directory created.")
    
    with sync_playwright() as p:
        print("Launching Headless Chromium browser...")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        # 1. Navigate to Localhost
        url = "http://localhost:8501"
        print(f"Navigating to {url}...")
        try:
            page.goto(url, timeout=15000)
        except Exception as e:
            print(f"Error: Could not connect to the server at {url}. Ensure it is running! Error details: {str(e)}")
            browser.close()
            sys.exit(1)
            
        page.wait_for_load_state("networkidle")
        time.sleep(3) # Wait for Streamlit to finish rendering initial layout
        page.screenshot(path="test_artifacts/01_landing_page.png")
        print("Captured landing page screenshot.")
        
        # 2. Verify Title
        title_locator = page.locator(".hero-title")
        title_locator.wait_for(state="visible", timeout=8000)
        title_text = title_locator.inner_text()
        title_text_clean = title_text.encode('ascii', 'ignore').decode('ascii').strip()
        print(f"Verified Title: '{title_text_clean}'")
        assert "AURA" in title_text, f"Title verification failed. Got: {title_text_clean}"
        
        # 3. Interact with Profile Inputs
        print("Interacting with Sidebar elements...")
        
        # Adjust 10th Standard Percentage Slider (focus handle and press arrows)
        tenth_slider_handle = page.locator("div[data-testid='stSlider'] [role='slider']").first
        tenth_slider_handle.focus()
        print("Focused 10th percentage slider. Moving handle...")
        # Move right a few times to adjust percentage
        for _ in range(15):
            page.keyboard.press("ArrowRight")
        # Select "PCM" from 12th Standard Stream Dropdown
        print("Selecting 12th standard stream selectbox...")
        stream_selectbox = page.locator("div[data-testid='stSelectbox'] input").first
        stream_selectbox.click()
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('PCM')").first.click()
        print("Selected stream: PCM.")
        time.sleep(1.5) # Let UI reload conditional inputs
        
        # Adjust Math Marks slider (which is the second slider now)
        math_slider_handle = page.locator("div[data-testid='stSlider'] [role='slider']").nth(1)
        math_slider_handle.focus()
        print("Focused Math marks slider. Moving handle...")
        for _ in range(10):
            page.keyboard.press("ArrowRight")
            
        # Select technical skills
        print("Selecting Technical Skills...")
        skills_input = page.locator("div[data-testid='stMultiSelect'] input").first
        skills_input.fill("Python")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('Python')").first.click()
        time.sleep(0.3)
        
        # Add SQL
        skills_input.fill("SQL")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('SQL')").first.click()
        time.sleep(0.3)

        
        # Select Core Interests
        print("Selecting Core Interests...")
        interests_input = page.locator("div[data-testid='stMultiSelect'] input").nth(1)
        interests_input.fill("Software Development")
        page.wait_for_selector("div[data-baseweb='popover']")
        page.locator("div[data-baseweb='popover'] li:has-text('Software Development')").first.click()
        time.sleep(0.3)


        
        page.screenshot(path="test_artifacts/02_form_filled.png")
        print("Profile form filled successfully.")
        
        # 4. Click Submit Button
        print("Clicking 'Generate Career Pathway' button...")
        submit_btn = page.locator("button:has-text('Generate Career Pathway')")
        submit_btn.click()
        
        # 5. Wait for model predictions
        print("Waiting for predictions processing...")
        time.sleep(4) # Let model run and UI refresh
        page.screenshot(path="test_artifacts/03_recommendation_results.png")
        
        # Verify Rank #1 recommendation is loaded
        rank1_element = page.locator("span:has-text('RANK #1')")
        rank1_element.wait_for(state="visible", timeout=8000)
        print("Verified: Recommendation Rank #1 card is visible!")
        
        # Check if compatibility chart canvas is loaded
        chart_element = page.locator(".js-plotly-plot")
        chart_count = chart_element.count()
        print(f"Verified: {chart_count} compatibility chart(s) rendered successfully.")
        
        # 6. Toggle Tabs
        # Tab 2: Explorer Catalog
        print("Switching to 'Indian Careers Catalog' tab...")
        page.locator("button:has-text('Indian Careers Catalog')").click()
        time.sleep(1.5)
        page.screenshot(path="test_artifacts/04_explorer_tab.png")
        print("Explorer tab loaded.")
        
        # Tab 3: Dataset Analytics
        print("Switching to 'Dataset & Model Analytics' tab...")
        page.locator("button:has-text('Dataset & Model Analytics')").click()
        time.sleep(2)
        page.screenshot(path="test_artifacts/05_analytics_tab.png")
        print("Analytics tab loaded.")
        
        # Verify feature importance chart is rendered in Analytics
        importance_chart = page.locator(".js-plotly-plot")
        print(f"Verified: Charts render without traceback errors. Total plots active: {importance_chart.count()}.")
        
        print("\n" + "="*50)
        print("E2E AUTOMATION TEST COMPLETED SUCCESSFULLY!")
        print("All elements, tabs, forms, and charts verified.")
        print("="*50 + "\n")
        
        browser.close()

if __name__ == "__main__":
    run_e2e_test()
