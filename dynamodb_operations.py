
from datetime import datetime, timezone
from aws_config import get_dynamodb_resource

TABLE_NAME = "filevaultmetadata"


def get_table():
    dynamodb = get_dynamodb_resource()
    return dynamodb.Table(TABLE_NAME)


def save_metadata(file_id, file_name, file_size, category, s3_key):
    """Save uploaded file details in DynamoDB."""

    table = get_table()

    table.put_item(
        Item={
            "file_id": file_id,
            "file_name": file_name,
            "file_size": file_size,
            "category": category,
            "s3_key": s3_key,
            "uploaded_at": datetime.now(timezone.utc).isoformat()
        }
    )


def get_file_metadata(file_id):
    """Find a file using its SHA-256 hash."""

    table = get_table()

    response = table.get_item(
        Key={"file_id": file_id}
    )

    return response.get("Item")


def get_all_files():
    """Retrieve all file metadata."""

    table = get_table()
    response = table.scan()

    return response.get("Items", [])


def delete_metadata(file_id):
    """Delete file metadata from DynamoDB."""

    table = get_table()

    table.delete_item(
        Key={"file_id": file_id}
    )
