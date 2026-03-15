from playwright.sync_api import sync_playwright
import json
import os
from utils.config import Config



# ----------------------------
# BEFORE ALL
# ----------------------------
def before_all(context):

    print("=== before_all ===")

    # Start Playwright
    context.playwright = sync_playwright().start()

    # Launch browser once
    context.browser = context.playwright.chromium.launch(
        headless=False,
        slow_mo=0
    )

    # Base directory
    base_dir = os.getcwd()

    # Reports folder
    context.reports_dir = os.path.join(base_dir, "reports")

    if not os.path.exists(context.reports_dir):
        os.makedirs(context.reports_dir)

    # Load JSON test data
    json_path = os.path.join(base_dir, "input-files", "test-data.json")

    with open(json_path) as f:
        context.testdata = json.load(f)

    # App URLs (enterprise style)
    context.app_url = "https://the-internet.herokuapp.com"
    context.app_login_url = context.app_url + "/login"

    #utils
    context.config = Config()

    context.app_url = context.config.get("base_url")
    context.app_login_url = (
        context.app_url +
        context.config.get("login_path")
    )
# ----------------------------
# BEFORE FEATURE
# ----------------------------
def before_feature(context, feature):

    print(f"=== before_feature: {feature.name} ===")


# ----------------------------
# BEFORE SCENARIO
# ----------------------------
def before_scenario(context, scenario):

    print(f"=== before_scenario: {scenario.name} ===")

    # New page per scenario
    context.page = context.browser.new_page()


# ----------------------------
# BEFORE STEP
# ----------------------------
def before_step(context, step):

    print(f"--- before_step: {step.name}")


# ----------------------------
# AFTER STEP
# ----------------------------
def after_step(context, step):

    print(f"--- after_step: {step.name} | {step.status}")

    if step.status == "failed":

        screenshot_name = step.name.replace(" ", "_")

        screenshot_path = os.path.join(
            context.reports_dir,
            f"{screenshot_name}.png"
        )

        context.page.screenshot(path=screenshot_path)

        print(f"Screenshot saved: {screenshot_path}")


# ----------------------------
# AFTER SCENARIO
# ----------------------------
def after_scenario(context, scenario):

    print(f"=== after_scenario: {scenario.name} ===")

    if context.page:
        context.page.close()


# ----------------------------
# AFTER FEATURE
# ----------------------------
def after_feature(context, feature):

    print(f"=== after_feature: {feature.name} ===")


# ----------------------------
# AFTER ALL
# ----------------------------
def after_all(context):

    print("=== after_all ===")

    context.browser.close()
    context.playwright.stop()