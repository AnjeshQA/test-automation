Feature: NEETprep PDF Download Functionality

  Background:
    Given the user is logged in to the NEETprep platform

  Scenario: Successfully download a PDF
    When I navigate to the Generate Revision page
    And I create a Revision dpp test
    And I select the Download PDF option
    Then the PDF file should be downloaded successfully