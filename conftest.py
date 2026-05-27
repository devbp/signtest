
# conftest.py
import pytest
from playwright.sync_api import sync_playwright
'''
# 1. This fixture launches the browser ONCE for the entire class
@pytest.fixture(scope="class")
def browser_context():
    with sync_playwright() as p:
        # Launch browser and create context (Traces/Videos live here)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            record_video_dir="videos/",
            record_video_size={"width": 1280, "height": 720}
        )
        
        # Start tracing for the whole session
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        
        # Hand the context over to the class
        yield context
        
        # TEARDOWN: This runs ONLY AFTER all tests in the class are finished
        context.tracing.stop(path="trace.zip")
        context.close()
        browser.close()

# 2. This fixture creates a page inside that single browser context
@pytest.fixture(scope="function")
def login_page(browser_context):
    # Use the context we created above
    page = browser_context.new_page()
    page.goto("https://puikinsh.github.io/login-forms/forms/glassmorphism/")
    page.wait_for_timeout(1000)
    
    yield page
    # Notice we don't close the page here; the context teardown handles it

'''

@pytest.fixture(scope="function",params=["chromium", "firefox", "webkit"])
def open_page(request) :
    browser_name=request.param
    with sync_playwright() as p:
        # 1. Setup: Launch browser and create context with video enabled
        browser = getattr(p, browser_name).launch(headless=False)
        #browser = p.webkit.launch(headless=False)
        context = browser.new_context(
            record_video_dir="videos/",
            record_video_size={"width": 1280, "height": 720}
        )
        
        # 2. Start tracing
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        
        # 3. Create the page and navigate to the base URL
        page = context.new_page()
        page.goto("https://puikinsh.github.io/login-forms/forms/glassmorphism/")
        page.wait_for_timeout(1000)  # Short initial wait for stability
        
        # 4. Hand the page over to the test function
        yield page
        
        # 5. Teardown: This runs AFTER the test completes
        # Saves the trace file named after the test execution
        context.tracing.stop(path=f"{browser_name}_trace.zip")
        context.close()
        browser.close()
        