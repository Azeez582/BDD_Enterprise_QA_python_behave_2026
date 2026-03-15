@component
Feature: Login with multiple users

    @regression
    Scenario Outline: Login test
        Given user opens login page
        When user enters username "<username>"
        And user enters password "<password>"
        Then login result should be shown

    Examples:
        | username | password |
        | tomsmith | SuperSecretPassword! |
        | wrong    | wrong |
