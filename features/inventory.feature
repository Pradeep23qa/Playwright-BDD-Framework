Feature: Inventory

  Background:
    Given user is on login page
    When user enters valid credentials
    And user clicks on login button
    Then user should see the inventory page

  Scenario: Adding products
    When user clicks on add to cart button
    Then user should see the number of items added to cart
    When user clicks on cart icon
    Then user should see the cart page