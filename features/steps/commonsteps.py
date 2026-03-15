from behave import given, then

@given("user opens login page")
def step_open(context):
    context.page.goto(context.app_login_url)

@then("login result should be shown")
def step_result(context):
    print("Login attempted")