import boto3
from behave import given, when, then
from botocore.exceptions import ClientError


@given("AWS credentials are configured for s3")
def step_credentials(context):
    assert context.s3_client is not None

@when('I check for the S3 bucket "{bucket_name}"')
def step_check_bucket(context, bucket_name):
    try:
        context.s3_client.head_bucket(Bucket=bucket_name)
        context.bucket_exists = True
    except ClientError:
        context.bucket_exists = False


@then("the bucket should exist")
def step_bucket_exists(context):
    assert context.bucket_exists is True, (
        "Expected bucket to exist, but it does not"
    )
