from behave import given, when
from pages.login_page import LoginPage


@given("user opens login page using pom")
def step_open(context):

    login = LoginPage(context.page)

    login.open(context.app_login_url)


@when('user logs in using pom "{user_key}"')
def step_login(context, user_key):

    user = context.testdata[user_key]

    login = LoginPage(context.page)

    login.login(
        user["username"],
        user["password"]
    )