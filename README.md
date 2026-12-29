# FileVault – Cloud Storage & File Analytics Platform

## Project Overview

FileVault is a cloud-based file management and analytics application developed using Python, AWS S3, DynamoDB, Boto3 and Streamlit.

The application allows users to upload, store, download, search and delete files securely in AWS S3. File metadata is maintained in Amazon DynamoDB, while an interactive Streamlit dashboard provides storage statistics and file categorization.

## Features

- **File Upload:** Upload files to Amazon S3.
- **File Download:** Retrieve and download stored files.
- **File Deletion:** Delete files from S3 and their metadata from DynamoDB.
- **Metadata Management:** Store filenames, file sizes, categories, upload timestamps, SHA-256 identifiers and S3 object keys.
- **Duplicate Detection:** Identify duplicate files using SHA-256 hashing.
- **Automatic Categorization:** Categorize files into Documents, Images, Videos and Other.
- **Search and Filtering:** Search files by name and filter by category.
- **Storage Analytics:** View total files, storage consumption, largest file and category distribution.
- **File Preview:** Preview supported image, PDF, TXT and CSV files.

## Technologies Used

- Python – Application development
- AWS S3 – Cloud file storage
- AWS DynamoDB – File metadata storage
- Boto3 – AWS integration
- Streamlit – Interactive dashboard
- Pandas – Data processing
- SHA-256 – Duplicate file detection

## Architecture

1. Users interact with the Streamlit dashboard.
2. Python processes uploaded files and calculates SHA-256 hashes.
3. Boto3 connects the application to AWS services.
4. Amazon S3 stores the actual files.
5. Amazon DynamoDB stores file metadata.
6. Streamlit displays file information and storage analytics.

## Project Structure

```text
FileVault/
├── app.py
├── aws_config.py
├── s3_operations.py
├── dynamodb_operations.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── FileVault_dashboard.png
    ├── dynamodb_metadata.png
    └── s3_storage.png
```

## Installation and Setup

### 1. Clone the repository


git clone YOUR_GITHUB_REPOSITORY_URL
cd FileVault


### 2. Create a virtual environment


python -m venv venv


### 3. Activate the environment

.\venv\Scripts\Activate.ps1


### 4. Install dependencies

pip install -r requirements.txt


### 5. Configure AWS credentials

Install AWS CLI and configure your credentials locally:


aws configure


Set the AWS region to `eu-north-1`.

Never upload AWS access keys, secret keys or credential files to GitHub.

### 6. Configure AWS resources

Create an S3 bucket and a DynamoDB table with the required configuration.

Configure an IAM user or role with appropriate permissions for the application.

Update the resource names and region in the application configuration if necessary.

### 7. Run the application


streamlit run app.py


## Project Screenshots

### FileVault Dashboard

![FileVault Dashboard](screenshots/FileVault_dashboard.png)

### Amazon S3 Storage

![S3 Storage](screenshots/s3_storage.png)

### DynamoDB Metadata

![DynamoDB Metadata](screenshots/dynamodb_metadata.png)

## Learning Outcomes

Through this project, I gained practical experience with:

- Cloud storage using Amazon S3.
- NoSQL database operations using DynamoDB.
- AWS integration using Python and Boto3.
- Building interactive applications using Streamlit.
- File processing and SHA-256 hashing.
- Managing cloud resources and IAM permissions.

## Future Enhancements

- User authentication and access control.
- Advanced analytics and reporting.
- Improved error handling and logging.

## Author

Developed as a cloud computing and Python portfolio project.