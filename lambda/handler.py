import json
import logging
import os


import boto3

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")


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
