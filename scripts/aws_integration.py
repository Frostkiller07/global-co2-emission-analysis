"""
aws_integration.py
------------------
This optional script connects to AWS S3 to download or upload your dataset.
"""

import boto3

# Replace with your AWS bucket details
bucket_name = 'data-analyst-co2-jeet'
file_key = 'co2_emissions.csv'
download_path = '../data/co2_emissions_downloaded.csv'

# Create S3 client
s3 = boto3.client('s3')

try:
    s3.download_file(bucket_name, file_key, download_path)
    print(f"✅ File downloaded from S3 to {download_path}")
except Exception as e:
    print("⚠️ Error downloading file from S3:", e)
