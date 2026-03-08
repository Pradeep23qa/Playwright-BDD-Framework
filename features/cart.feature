Feature: cart page

  Background:
    Given user is on login page
    When user enters valid credentials
    And user clicks on login button
    Then user should see the inventory page
    When user clicks on add to cart button
    Then user should see the number of items added to cart
    When user clicks on cart icon
    Then user should see the cart page

  Scenario: checkout functionality
    When user click on checkout button
    Then user should see the info page
    When user adds the details and clicks on continue button
    Then user should see the checkout overview
    When user clicks on finish button
    Then user should see the confirmation message