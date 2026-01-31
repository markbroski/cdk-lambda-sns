
Feature: Lambda function provisioning

  Scenario: The CSV upload Lambda function exists
    Given AWS credentials are configured for lambda
    When I look up the Lambda function named "CsvUploadHandler"
    Then the Lambda function should exist
    And the Lambda runtime should be "python3.12"

  @lambda_read
  Scenario: Lambda execution role can read from the bucket
    Given AWS credentials are configured for the bucket and the lambda
    # And a test file exists in the S3 bucket "uv-email"
    # When I assume the Lambda execution role
    # And I attempt to read the test file from S3
    # Then the read should succeed
 
