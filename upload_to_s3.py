import boto3
import os
import time

# Namma ready panna unique bucket name
BUCKET_NAME = "log-analyzer-security-project-gnana"
LOCAL_FILE = "auth.log"

def upload_logs_to_aws():
    # S3 Client-ah initialize panrom
    s3_client = boto3.client('s3')
    print(f"Monitoring {LOCAL_FILE} and streaming to S3 bucket: {BUCKET_NAME}...")
    
    while True:
        if os.path.exists(LOCAL_FILE):
            try:
                # S3-ku live-auth-logs.log-nu upload aagum
                s3_client.upload_file(LOCAL_FILE, BUCKET_NAME, "live-auth-logs.log")
                print("🔄 Successfully updated and synced logs to S3.")
            except Exception as e:
                print(f"❌ Error uploading to S3: {e}")
                
        time.sleep(10) # Ovvoru 10 seconds-kum cloud-la sync aagum

if __name__ == "__main__":
    upload_logs_to_aws()