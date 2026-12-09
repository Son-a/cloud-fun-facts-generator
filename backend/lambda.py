import boto3
import json
import random
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('CloudFacts')

def lambda_handler(event, context):
    response = table.scan( )
    items = response.get("Items" , [])

    if not items:
        return {
            'statusCode': 500,
            'body': json.dumps({"error": "No facts found"})
        }
    fact = random.choice(items)["Fact"]

    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps({
            "fact": fact
        })
    }
