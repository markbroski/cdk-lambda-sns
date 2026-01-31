import os
import boto3


def before_all(context):
    region = os.environ.get("AWS_DEFAULT_REGION") or os.environ.get("AWS_REGION")
    assert region, "AWS region must be set"
    context.lambda_name = "EmailNoticationStack-CsvUploadHandler"
    context.bucket_name = "uv-email"
    context.sns_topic_name = "CsvUploadEmailTopic" 
    context.session = boto3.Session(
        profile_name=os.environ.get("AWS_PROFILE"),
        region_name=region,
    )
    context.s3_client = context.session.client("s3")
    context.lambda_client = context.session.client("lambda")
    context.sns_client = context.session.client("sns")
