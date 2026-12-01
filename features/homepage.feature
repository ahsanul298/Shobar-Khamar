Feature: Public Shobar Khamar homepage
  The Bengali homepage should render its public content.

  Scenario: Homepage identifies the site and language
    Given I open the Bengali Shobar Khamar homepage
    Then the page title identifies Shobar Khamar
    And the document language is Bengali
    And the main heading is visible

  Scenario: Homepage shows its key information sections
    Given I open the Bengali Shobar Khamar homepage
    When I load the homepage sections
    Then the key homepage sections are present
