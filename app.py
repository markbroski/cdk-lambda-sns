#!/usr/bin/env python3

import os
from aws_cdk import App, Environment
from infra.stacks.s3_to_email_stack import EmailNotificationStack

app = App()

EmailNotificationStack(
    app,
    "EmailNotificationStack",
    env=Environment(
        account=os.environ["CDK_DEFAULT_ACCOUNT"],
        region=os.environ["CDK_DEFAULT_REGION"],
    ),
)

app.synth()
