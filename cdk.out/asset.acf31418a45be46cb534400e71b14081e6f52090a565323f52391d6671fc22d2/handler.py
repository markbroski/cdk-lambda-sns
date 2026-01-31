import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def main(event, context):
    """
    Basic Lambda handler for S3 ObjectCreated events.
    """

    logger.info("Lambda triggered")
    logger.info("Event received:")
    logger.info(json.dumps(event, indent=2))

    # Extract useful info (safe even if structure changes later)
    records = event.get("Records", [])
    for record in records:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        logger.info(f"New object uploaded: s3://{bucket}/{key}")

    return {
        "statusCode": 200,
        "message": "Processed S3 event",
    }
