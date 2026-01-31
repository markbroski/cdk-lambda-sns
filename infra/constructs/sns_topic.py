from aws_cdk import aws_sns as sns
from aws_cdk import aws_sns_subscriptions as subs
from constructs import Construct


def create_email_topic(
    scope: Construct,
    *,
    topic_id: str,
    email_addresses: list[str],
) -> sns.Topic:
    """
    Create an SNS topic and subscribe email recipients.

    Args:
        scope: Parent CDK construct (usually the Stack)
        topic_id: Logical ID for the SNS topic
        email_addresses: List of email addresses to subscribe

    Returns:
        The created SNS Topic
    """
    topic = sns.Topic(
        scope,
        topic_id,
        display_name="CSV Upload Notifications",
    )

    for email in email_addresses:
        topic.add_subscription(
            subs.EmailSubscription(email)
        )

    return topic
