from aws_cdk import Stack
from aws_cdk import aws_lambda as _lambda
# from aws_cdk import aws_s3 as s3
# from aws_cdk import aws_s3_notifications as s3n
from aws_cdk import Duration
from constructs import Construct
from aws_cdk import aws_sns as sns
from infra.constructs.bucket import buildBucket
from infra.constructs.sns_topic import create_email_topic
class EmailNotificationStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        bucket = buildBucket(self)
        # --- Allow S3 to invoke Lambda on .csv uploads ---

        emails = [
            "mark@mbroski.com",
        ]

        topic: sns.Topic = create_email_topic(
            self,
            topic_id="CsvUploadEmailTopic",
            email_addresses=emails,
        )
        csv_lambda = _lambda.Function(
            self,
            "CsvUploadHandler",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="handler.main",
            code=_lambda.Code.from_asset("lambda"),
            timeout=Duration.seconds(30),
        )
        # bucket.add_event_notification(
        #     s3.EventType.OBJECT_CREATED,
        #     s3n.LambdaDestination(csv_lambda),
        #     s3.NotificationKeyFilter(suffix=".csv"),
        # )
        bucket.grant_read(csv_lambda)
        # topic.grant_publish(csv_lambda)

        # csv_lambda.add_environment(
        #     "TOPIC_ARN",
        #     topic.topic_arn,
        # )
