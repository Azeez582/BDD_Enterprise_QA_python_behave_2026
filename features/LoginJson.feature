@product
Feature: Login using JSON data

@regression
Scenario Outline: Login using JSON key
  Given user opens login page
  When user logs in using "<user_key>"
  Then login result should be shown

Examples:
  | user_key |
  | valid_user |
  | invalid_user |