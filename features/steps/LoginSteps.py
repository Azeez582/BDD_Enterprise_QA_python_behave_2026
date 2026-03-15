from behave import given, then





@then("page title should be correct")
def step_check_title(context):
    title = context.page.title()
    print(title)