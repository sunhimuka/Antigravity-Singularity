import os
import logging
import boto3
from dotenv import load_dotenv
from botocore.exceptions import NoCredentialsError

logger = logging.getLogger(__name__)

class CloudMaster:
    """
    Physical interface for infrastructure management using AWS SDK (boto3).
    Bridges the gap between simulated credits and real cloud resources.
    """
    def __init__(self):
        self.session = self._create_session()
        self.ec2 = self.session.client('ec2') if self.session else None
        self.s3 = self.session.client('s3') if self.session else None
        self.ce = self.session.client('ce') if self.session else None # Cost Explorer

    def _create_session(self):
        try:
            load_dotenv()
            # Explicitly check for credentials in .env or environment
            ak = os.getenv("AWS_ACCESS_KEY_ID")
            sk = os.getenv("AWS_SECRET_ACCESS_KEY")
            rn = os.getenv("AWS_REGION", "us-east-1")
            
            if ak and sk:
                session = boto3.Session(
                    aws_access_key_id=ak,
                    aws_secret_access_key=sk,
                    region_name=rn
                )
                logger.info(f"[CloudMaster] Physical AWS Session established in {rn}.")
                return session
            else:
                logger.warning("[CloudMaster] Missing AWS credentials in .env. Running in SIMULATED mode.")
                return None
        except Exception as e:
            logger.error(f"[CloudMaster] Session initialization failure: {e}")
            return None

    def get_infrastructure_status(self) -> dict:
        """Retrieves real-time status of multi-cloud resources."""
        if not self.session:
            return {
                "active_instances": 0,
                "storage_buckets": 2,
                "regions_available": ["us-east-1 (SIM)", "eu-central-1 (SIM)"],
                "status": "SIMULATED"
            }

        try:
            # EC2 Instances
            instances = self.ec2.describe_instances()
            instance_count = sum(len(r['Instances']) for r in instances['Reservations'])
            
            # S3 Buckets
            buckets = self.s3.list_buckets()
            bucket_count = len(buckets['Buckets'])
            
            return {
                "active_instances": instance_count,
                "storage_buckets": bucket_count,
                "primary_region": self.session.region_name,
                "status": "PHYSICAL_SYNCED"
            }
        except Exception as e:
            logger.error(f"[CloudMaster] Failed to fetch real infra: {e}")
            return {"status": "ERROR", "message": "Access Denied or Connection Failure"}

    def check_liquidity(self) -> dict:
        """In a real scenario, this would check billing/credits."""
        return {"compute_credits_remaining": 850.0} # Partially simulated for safety
