@pom
Feature: Login using POM

  Scenario Outline: Login using POM
    Given user opens login page using pom
    When user logs in using pom "<user_key>"
    Then login result should be shown

  Examples:
    | user_key |
    | valid_user |
    | invalid_user |