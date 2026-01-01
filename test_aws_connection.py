import boto3
import os
from dotenv import load_dotenv

load_dotenv()

def test_aws():
    ak = os.getenv("AWS_ACCESS_KEY_ID", "").strip()
    sk = os.getenv("AWS_SECRET_ACCESS_KEY", "").strip()
    rn = os.getenv("AWS_REGION", "ap-northeast-1").strip()
    
    print(f"Testing AWS with Key ID: [{ak}]")
    print(f"Region: {rn}")
    
    try:
        session = boto3.Session(
            aws_access_key_id=ak,
            aws_secret_access_key=sk,
            region_name=rn
        )
        sts = session.client('sts')
        identity = sts.get_caller_identity()
        print(f"--- SUCCESS! ---")
        print(f"Account: {identity['Account']}")
        print(f"ARN: {identity['Arn']}")
    except Exception as e:
        print(f"--- FAILURE ---")
        print(f"Error: {e}")

if __name__ == "__main__":
    test_aws()
