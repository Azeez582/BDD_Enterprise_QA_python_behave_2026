from behave import given, when, then





@when('user logs in using "{user_key}"')
def step_login(context, user_key):

    user = context.testdata[user_key]

    context.page.fill("#username", user["username"])
    context.page.fill("#password", user["password"])
    context.page.click("button[type=submit]")

