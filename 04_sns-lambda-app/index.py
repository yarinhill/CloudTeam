import boto3
import datetime
import os
import logging

s3 = boto3.client('s3')
BUCKET_NAME = os.environ['BUCKET_NAME']

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info(f"Received event: {event}")

    for record in event['Records']:
        sns_message = record['Sns']['Message']
        message_id = record['Sns']['MessageId']
        logger.info(f"Processing SNS message {message_id}: {sns_message}")

        timestamp = datetime.datetime.now().strftime('%Y-%m-%d-%H-%M-%S')
        filename = f'sns-{timestamp}-{message_id}.txt'

        try:
            logger.info(f"Saving message to S3 bucket {BUCKET_NAME} with filename: {filename}")
            s3.put_object(Bucket=BUCKET_NAME, Key=filename, Body=sns_message)
            logger.info('Message saved to S3 successfully')
        except Exception as e:
            logger.error(f"Error saving message to S3: {e}")
            raise e

    return {
        'statusCode': 200,
        'body': 'Successfully processed SNS message(s)'
    }
