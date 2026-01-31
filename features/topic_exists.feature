
Feature: SNS topic provisioning

  Scenario: The CSV upload SNS topic exists with expected subscriptions
    Given AWS credentials are configured for sns
    When I look up the SNS topic named "CsvUploadEmailTopic"
    Then the SNS topic should exist
    And the SNS topic should have the following email subscriptions
      | email |
      | mark@mbroski.com   |
