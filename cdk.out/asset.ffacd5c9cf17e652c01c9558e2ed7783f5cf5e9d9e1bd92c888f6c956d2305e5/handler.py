import json
import logging
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "vendor"))

import boto3
import yaml

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")

RECIPIENTS_KEY = "recipients.yaml"

sns = boto3.client("sns")
TOPIC_ARN = os.environ["TOPIC_ARN"]

def main(event, context):
    logger.info("Lambda triggered")
    logger.info("Event received:")
    logger.info(json.dumps(event, indent=2))

    records = event.get("Records", [])
    for record in records:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        csv_contents = load_csv_contents(bucket, key)
        preview = csv_contents.splitlines()[:5]
        for line in preview:
            logger.info(
                "CSV preview line",
                extra={"line": line},
            )
        logger.info(
            f"New object uploaded: s3://{bucket}/{key}"
        )  # Extract useful info (safe even if structure changes later)
        recipients = load_recipients(bucket)
        logger.info(
            "Loaded recipients",
            extra={"count": len(recipients)},
        )

        subject = "New CSV Uploaded"

        body = (
            f"A new CSV file was uploaded.\n\n"
            f"Bucket: {bucket}\n"
            f"Key: {key}\n\n"
            f"Contents:\n"
            f"{csv_contents}"
        )
        logger.info(body)

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject=subject,
            Message=body,
        )
    return {
        "statusCode": 200,
        "message": "Processed S3 event",
    }


def load_recipients(bucket: str) -> list[dict]:
    """
    Load and parse recipients.yaml from S3.
    """
    logger.info(f"Loading recipients from s3://{bucket}/{RECIPIENTS_KEY}")

    response = s3.get_object(
        Bucket=bucket,
        Key=RECIPIENTS_KEY,
    )

    body = response["Body"].read().decode("utf-8")
    data = yaml.safe_load(body)

    if not isinstance(data, list):
        raise ValueError("recipients.yaml must be a list")

    return data


def load_csv_contents(bucket: str, key: str) -> str:
    """
    Load the contents of a CSV file from S3 and return it as a string.
    """
    logger.info(
        "Loading CSV file",
        extra={
            "s3_bucket": bucket,
            "s3_key": key,
        },
    )

    response = s3.get_object(
        Bucket=bucket,
        Key=key,
    )

    return response["Body"].read().decode("utf-8")
