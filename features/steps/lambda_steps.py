
from behave import given, when, then 
from botocore.exceptions import ClientError
from features.steps.finder import locate_lambda
from pprint import pprint

@given("AWS credentials are configured for lambda")
def step_credentials(context):
    # No-op: session and clients are created in environment.py
    context.lambda_client = context.session.client("lambda")


@when('I look up the Lambda function named "{function_name}"')
def step_lookup_lambda(context, function_name):
    context.lambda_function = locate_lambda(context.lambda_client,context.lambda_name)
    assert context.lambda_function is not None, "No lambda found"
    
@then("the Lambda function should exist")
def step_lambda_exists(context):
    assert context.lambda_function is not None, (
        "Expected Lambda function to exist, but it was not found"
    )


@then('the Lambda runtime should be "{expected_runtime}"')
def step_lambda_runtime(context, expected_runtime):
    actual_runtime = context.lambda_function["Runtime"]
    assert actual_runtime == expected_runtime, (
        f"Expected runtime '{expected_runtime}', but got '{actual_runtime}'"
    )

