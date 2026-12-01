Feature: Homepage screenshot
  Desktop screenshots provide visual evidence of the public homepage.

  Scenario: Save a desktop homepage screenshot
    Given I open the Bengali Shobar Khamar homepage
    When I capture the desktop homepage screenshot
    Then the homepage screenshot is saved
