from playwright.sync_api import sync_playwright
import json



def before_all(context):
    print("before_all running")

    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False)
    #Load Json
    with open("input-files/test-data.json") as f:
        context.testdata = json.load(f)

def before_scenario(context, scenario):
    print("before_scenario running")

    context.page = context.browser.new_page()
    context.app_url = "https://the-internet.herokuapp.com"
    context.app_login_url = context.app_url + "/login"


def after_scenario(context, scenario):
    print("after_scenario running")

    context.page.close()


def after_all(context):
    print("after_all running")

    context.browser.close()
    context.playwright.stop()