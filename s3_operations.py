
import hashlib
from aws_config import get_s3_client

BUCKET_NAME = "filevault-newbuck"


def calculate_file_hash(file_bytes):
    """Generate SHA-256 hash for duplicate detection."""
    return hashlib.sha256(file_bytes).hexdigest()


def upload_file(file_bytes, file_name):
    """Upload a file to S3."""
    s3 = get_s3_client()

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=file_bytes
    )

    return f"File '{file_name}' uploaded successfully!"


def download_file(file_name):
    """Download a file from S3."""
    s3 = get_s3_client()

    response = s3.get_object(
        Bucket=BUCKET_NAME,
        Key=file_name
    )

    return response["Body"].read()


def delete_file(file_name):
    """Delete a file from S3."""
    s3 = get_s3_client()

    s3.delete_object(
        Bucket=BUCKET_NAME,
        Key=file_name
    )

    return f"File '{file_name}' deleted successfully!"
