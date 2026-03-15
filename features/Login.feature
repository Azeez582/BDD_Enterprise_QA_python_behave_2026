@component
Feature: Login functionality
  @sanity
  Scenario: Open login page
    Given user opens login page
    Then page title should be correct