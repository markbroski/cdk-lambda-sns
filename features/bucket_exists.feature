


Feature: S3 bucket provisioning

  Scenario: The uv-email bucket exists
    Given AWS credentials are configured for s3
    When I check for the S3 bucket "uv-email"
    Then the bucket should exist
