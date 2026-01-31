#!/usr/bin/env python3

import os
from aws_cdk import App, Environment
from uv_email_stack import UvEmailStack

app = App()

UvEmailStack(
    app,
    "UvEmailStack",
    env=Environment(
        account=os.environ["CDK_DEFAULT_ACCOUNT"],
        region=os.environ["CDK_DEFAULT_REGION"],
    ),
)

app.synth()
