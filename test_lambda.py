import unittest
from unittest.mock import patch, MagicMock
import json

# Patch boto3.resource before importing the Lambda function
@patch('lambda_function.boto3.resource')
def load_and_test(mock_boto):
    # Create a mock table
    mock_table = MagicMock()
    # Simulate DynamoDB update_item returning a count of 1
    mock_table.update_item.return_value = {"Attributes": {"count": 1}}
    
    # Make boto3.resource().Table(...) return our mock table
    mock_boto.return_value.Table.return_value = mock_table

    # Now import the Lambda function; it will use the patched boto3
    import lambda_function
    response = lambda_function.lambda_handler({}, None)
    return response, mock_table

class TestVisitorLambda(unittest.TestCase):

    def test_lambda_returns_count(self):
        # Call the helper function
        response, mock_table = load_and_test()

        # Check the status code
        self.assertEqual(response['statusCode'], 200)

        # Parse the JSON body
        body = json.loads(response['body'])

        # Check that 'count' exists and is an integer
        self.assertIn('count', body)
        self.assertIsInstance
