Feature: Public homepage navigation
  Public links should have destinations and expected labels.

  Scenario: Homepage links have destinations
    Given I open the Bengali Shobar Khamar homepage
    When I inspect the public homepage links
    Then every homepage link has a destination
    And the expected public navigation labels are present
    And some links point to the Shobar Khamar website
