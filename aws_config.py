import boto3

AWS_REGION = "eu-north-1"

def get_s3_client():
    return boto3.client("s3", region_name=AWS_REGION)

def get_dynamodb_resource():
    return boto3.resource("dynamodb", region_name=AWS_REGION)


if __name__ == "__main__":
    s3 = get_s3_client()
    dynamodb = get_dynamodb_resource()

    bucket_name = "filevault-newbuck"
    table_name = "filevaultmetadata"

    print("Testing S3 connection...")
    response = s3.list_objects_v2(
        Bucket=bucket_name,
        MaxKeys=5
    )
    print("S3 connection successful!")
    print("Files found:", response.get("KeyCount", 0))

    print("\nTesting DynamoDB connection...")
    table = dynamodb.Table(table_name)
    print("Table status:", table.table_status)
    print("DynamoDB connection successful!")
