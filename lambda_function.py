def lambda_handler(event, context):

    name = event["name"]

    return {
        "statusCode": 200,
        "body": "Hello " + name + ", Welcome to AWS Lambda"
    }