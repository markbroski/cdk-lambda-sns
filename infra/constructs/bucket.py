from aws_cdk import Stack

from aws_cdk import aws_s3 as s3

from aws_cdk import RemovalPolicy


def buildBucket(stack: Stack):
    return s3.Bucket(
        stack,
        "UvEmailBucket",
        bucket_name="uv-email",
        removal_policy=RemovalPolicy.DESTROY,
        auto_delete_objects=True,
    )
