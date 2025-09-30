#!/usr/bin/env python3

import boto3
from botocore.config import Config

def check_localstack():
    try:
        # Configure boto3 to use LocalStack
        config = Config(
            connect_timeout=3,
            read_timeout=3,
            retries={'max_attempts': 0}
        )

        # Test S3 service as a representative check
        s3_client = boto3.client(
            's3',
            endpoint_url='http://localhost:4566',
            aws_access_key_id='test',
            aws_secret_access_key='test',
            region_name='us-east-1',
            config=config
        )

        # Try to list buckets - this will verify LocalStack is responding
        s3_client.list_buckets()
        print("SUCCESS")
    except Exception as e:
        print("FAILED")

if __name__ == "__main__":
    check_localstack()