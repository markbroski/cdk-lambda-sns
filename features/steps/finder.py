from pprint import pprint


def locate_lambda(lambda_client, function_name: str):

    paginator = lambda_client.get_paginator("list_functions")

    for page in paginator.paginate():
        for fn in page.get("Functions", []):
            if function_name in fn["FunctionName"]:
                return fn

def locate_bucket(bucket_client, bucket_name: str):

    buckets = bucket_client.list_buckets().get("Buckets", [])

    for bucket in buckets:
        if bucket.Name == bucket_name:
            return bucket

def locate_topic(sns_client, topic_arn):
    paginator = sns_client.get_paginator("list_topics")
    for page in paginator.paginate():
        for topic in page.get("Topics", []):
            if topic_arn in topic["TopicArn"]:
                return topic["TopicArn"]

def locate_subscriptions(sns_client, topic_arn):
    paginator = sns_client.get_paginator("list_subscriptions_by_topic")
    subscriptions = []
    for page in paginator.paginate(TopicArn=topic_arn):
        for sub in page.get("Subscriptions", []):
            subscriptions.append(sub)
    return subscriptions

    
            
