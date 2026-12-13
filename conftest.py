import pytest_html
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os
import pytest

load_dotenv()


@pytest.fixture(scope="function") # open browser _> create user -> logout
def page():
    """
    ***********************************************************************************
    Author : Nagaraju B
    Creation Date : Dec 2026
    Purpose : Pytest fixture to launch a browser page using Playwright based on configuration
    Reads browser type and headless mode from configuration file.
    ***********************************************************************************
    """
    headless_mode = False
    video_dir = "test-results/videos"
    os.makedirs(video_dir, exist_ok=True)
    browser_name = str(os.getenv("APP_BROWSER"))
    app_url = str(os.getenv("APP_URL"))
    with sync_playwright() as p:
        try:
            launch_options = {"headless": headless_mode}
            match browser_name:
                case "chrome":
                    launch_options["channel"] = "chrome"
                    browser = p.chromium.launch(**launch_options)
                case "edge":
                    launch_options["channel"] = "msedge"
                    browser = p.chromium.launch(**launch_options)
                case "chromium":
                    browser = p.chromium.launch(**launch_options)
                case "firefox":
                    browser = p.firefox.launch(**launch_options)
                case "webkit":
                    browser = p.webkit.launch(**launch_options)
                case _:
                    raise ValueError(f"Unsupported browser: {browser_name}")
            context = browser.new_context()
            page = context.new_page()
            page.goto(app_url)
            yield page
            page.close()
            browser.close()

        except Exception as e:
            msg = f"Error in page fixture while launching browser - {browser_name} - setup "
            raise RuntimeError(msg) from e


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # Store report against test node
    setattr(item, f"rep_{report.when}", report)
    # Step 2: Capture screenshot only when test fails
    if report.when == "call" and report.failed:
        # Get Playwright page fixture
        page = item.funcargs.get("page")
        if page is not None:
            # Create screenshot directory
            screenshot_dir = os.path.join(os.getcwd(),"test-results","screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir,f"{item.name}.png")
            try:
                # Capture screenshot
                page.screenshot(path=screenshot_path,full_page=True)
                print("Screenshot saved:", screenshot_path)
                # Attach screenshot to HTML report
                extras = getattr(report, "extras", [])
                extras.append(pytest_html.extras.image(screenshot_path,name="Failure Screenshot"))
                report.extras = extras
                print("Screenshot attached to HTML report")
            except Exception as e:
                print("Screenshot capture failed:", str(e))
