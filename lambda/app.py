import json
import boto3
import os
import uuid
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('TABLE_NAME', 'UsersTable')
table = dynamodb.Table(table_name)

# Helper to convert DynamoDB Decimal to Python float/int for JSON serialization
class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            if obj % 1 == 0:
                return int(obj)
            return float(obj)
        return super(DecimalEncoder, self).default(obj)

def build_response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body, cls=DecimalEncoder)
    }

def lambda_handler(event, context):
    print(f"Received event: {json.dumps(event)}")
    
    http_method = event.get('httpMethod')
    path = event.get('path')
    
    try:
        if http_method == 'GET' and path == '/users':
            # Get all users
            response = table.scan()
            return build_response(200, response.get('Items', []))
            
        elif http_method == 'POST' and path == '/users':
            # Create a new user
            body = json.loads(event.get('body', '{}'))
            
            if not body or 'name' not in body or 'email' not in body:
                return build_response(400, {'message': 'Missing required fields: name, email'})
                
            user_id = str(uuid.uuid4())
            item = {
                'userId': user_id,
                'name': body['name'],
                'email': body['email'],
                'role': body.get('role', 'user')
            }
            
            table.put_item(Item=item)
            return build_response(201, {'message': 'User created successfully', 'userId': user_id})
            
        elif http_method == 'GET' and path.startswith('/users/'):
            # Get specific user
            user_id = event['pathParameters']['userId']
            response = table.get_item(Key={'userId': user_id})
            
            if 'Item' in response:
                return build_response(200, response['Item'])
            else:
                return build_response(404, {'message': 'User not found'})
                
        else:
            return build_response(404, {'message': f'Route {http_method} {path} not found'})
            
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return build_response(500, {'message': 'Internal server error'})
