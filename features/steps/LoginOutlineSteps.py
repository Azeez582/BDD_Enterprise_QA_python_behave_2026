from behave import given, when, then



@when('user enters username "{username}"')
def step_user(context, username):
    context.page.fill("#username", username)


@when('user enters password "{password}"')
def step_pass(context, password):
    context.page.fill("#password", password)
    context.page.click("button[type=submit]")


