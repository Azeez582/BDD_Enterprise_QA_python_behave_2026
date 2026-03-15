from behave import given, when
from actions.login_actions import LoginActions
from utils.credential_manager import CredentialManager

@given("user opens login page using pom")
def step_open(context):

    actions = LoginActions(context.page)

    actions.open_login(context.app_login_url)


@when("user logs in with saved credential")
def step_login(context):

    user = CredentialManager.get_username()
    pwd = CredentialManager.get_password()

    actions = LoginActions(context.page)

    actions.login_with_user(user, pwd)