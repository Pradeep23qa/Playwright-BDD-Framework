Feature: Login functionality

  Scenario: successful login
    Given user is on login page
    When user enters valid credentials
    And user clicks on login button
    Then user should see the inventory page

  Scenario: Invalid Login
    Given user is on login page
    When user enters invalid credentals
    And user clicks on login button
    Then error message should be displayed