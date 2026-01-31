import boto3
import json
lambda_client = boto3.client('lambda')


functions = lambda_client._functions = lambda_client.list_functions()["Functions"]
filtered_functions = [f for f in functions if "CsvUploadHandler" in f["FunctionName"]]
print(json.dumps(filtered_functions))


