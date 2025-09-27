import unittest
from unittest.mock import patch, MagicMock
import json

# Import lambda function after we create the patch for boto3.resource
@patch('lambda_function.boto3.resource')
def load_and_test(mock_boto):
    # Create the mock table and its update_item return value
    mock_table = MagicMock()
    mock_table.update_item.return_value = {'Attributes': {'count': 1}}

    # Make boto3.resource().Table(...) return our mock_table
    mock_boto.return_value.Table.return_value = mock_table

    # Now import the handler (module import will use patched boto3)
    import lambda_function
    response = lambda_function.lambda_handler({}, None)
    return response, mock_table

class TestVisitorLambda(unittest.TestCase):

    def test_lambda_returns_count(self):
        response, mock_table = load_and_test()
        # response is the Lambda return dict
        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertIn('count', body)
        self.assertIsInstance(body['count'], int)
        self.assertEqual(body['count'], 1)
        mock_table.update_item.assert_called_once()

if __name__ == '__main__':
    unittest.main()
