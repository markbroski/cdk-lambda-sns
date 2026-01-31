from behave import when, then, given
from botocore.exceptions import ClientError
import json
from behave.api.pending_step import StepNotImplementedError
from pprint import pprint
import uuid
from features.steps.finder import locate_lambda

TEST_OBJECT_KEY = f"behave-test/{uuid.uuid4()}.txt"
TEST_OBJECT_BODY = b"lambda read test"


@given("AWS credentials are configured for the bucket and the lambda")
def step_credentials(context):
    context.s3 = context.session.client("s3")
    context.bucket = "bucket"
    context.lambda_function = locate_lambda(context.lambda_client, context.lambda_name)
    assert context.lambda_function is not None, "No lambda found"
    


