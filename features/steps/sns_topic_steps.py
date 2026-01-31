import boto3
from behave import given, when, then
from botocore.exceptions import ClientError
from features.steps.finder import locate_topic, locate_subscriptions
from pprint import pprint

@given("AWS credentials are configured for sns")
def step_credentials(context):
    context.sns_client is not None, "SNS client not set"

@when('I look up the SNS topic named "{topic_name}"')
def step_lookup_topic(context, topic_name):
    context.topic_arn = locate_topic(context.sns_client, context.sns_topic_name)


@then("the SNS topic should exist")
def step_topic_exists(context):
    assert context.topic_arn is not None, "Expected SNS topic to exist, but it was not found"


@then("the SNS topic should have the following email subscriptions")
def step_check_subscriptions(context):
    expected_emails = {row["email"] for row in context.table}

    actual_emails = set()
    subscriptions = locate_subscriptions(context.sns_client, context.topic_arn)
    for sub in subscriptions:
        if sub["Protocol"] == "email":
            actual_emails.add(sub["Endpoint"])

    assert expected_emails == actual_emails, (
        f"Expected email subscriptions {expected_emails}, "
        f"but found {actual_emails}"
    )
