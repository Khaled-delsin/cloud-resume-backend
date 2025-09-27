import os
import json
import boto3

TABLE_NAME = os.environ.get("TABLE_NAME","visitor")
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    try:
        # Use a single fixed partition key "visitor"
        resp = table.update_item(
            Key={'id': 'visitor'},
            UpdateExpression="SET #c = if_not_exists(#c, :start) + :inc",
            ExpressionAttributeNames={'#c': 'count'},
            ExpressionAttributeValues={':inc': 1, ':start': 0},
            ReturnValues="UPDATED_NEW"
        )
        new_count = int(resp['Attributes']['count'])
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'   # CORS
            },
            'body': json.dumps({'count': new_count})
        }
    except Exception as e:
        print("ERROR:", e)
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'Internal Server Error'})
        }
