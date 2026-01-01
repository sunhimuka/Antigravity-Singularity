import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def setup_ignition_bucket():
    bucket_name = "antigravity-singularity-dna"
    region = os.getenv("AWS_REGION", "ap-northeast-1")
    
    print(f"Ensuring S3 bucket '{bucket_name}' exists in {region}...")
    
    s3 = boto3.client('s3', region_name=region)
    
    try:
        s3.head_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' already exists.")
    except:
        print(f"Creating bucket '{bucket_name}'...")
        if region == "us-east-1":
            s3.create_bucket(Bucket=bucket_name)
        else:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={'LocationConstraint': region}
            )
        print("Bucket created successfully.")

if __name__ == "__main__":
    setup_ignition_bucket()
