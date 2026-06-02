# Serverless AWS Cloud Security Log Analyzer Pipeline

A real-time, event-driven security monitoring system that simulates system authentication logs, streams them securely to AWS S3, and automatically analyzes them for brute-force attacks using a serverless AWS Lambda engine and Amazon CloudWatch.

## 🛠️ Tech Stack & Cloud Services
- **Programming Language:** Python 3.12 (Boto3 SDK)
- **AWS Infrastructure:** - **Amazon S3:** Used as a centralized landing zone for authorization log files.
  - **AWS Lambda:** Serverless compute microservice triggered instantly upon object creation.
  - **Amazon CloudWatch:** Centralized log stream dashboard for real-time threat monitoring and metric analysis.
  - **AWS IAM:** Managed role execution policies for secure multi-resource access.

## 📐 Project Architecture
1. **Local Automation:** A local Python framework generates authentication logs (`auth.log`) simulating server access data.
2. **Dynamic Ingestion:** A background script continuously checks for local changes and synchronizes/uploads payloads to Amazon S3 every 10 seconds via Boto3.
3. **Event-Driven Analysis:** S3 publishes an object creation trigger event straight to AWS Lambda.
4. **Threat Detection:** The Lambda function splits text streams line-by-line using heuristics to detect multiple `Failed Password` alerts aimed at administrative targets (e.g., `root` user) to catch brute-force vectors.

## 📂 Repository File Structure
- `log_generator.py`: Generates mock live authorization traffic metrics.
- `upload_to_s3.py`: Automates continuous multi-part upload syncing to the target S3 bucket.
- `README.md`: System documentation and deployment instructions.

## 🚀 How to Run the Project Locally
1. **Configure AWS CLI:** Run `aws configure` in your terminal and pass your secure access credentials and set default output to `json`.
2. **Start Log Generator:** Run `python log_generator.py` in one terminal window.
3. **Start S3 Sync Client:** Open a parallel terminal window and execute `python upload_to_s3.py`.
4. **Monitor Analytics:** Navigate to the AWS Console, look up **CloudWatch Logs**, and select the `/aws/lambda/security-log-parser` stream to view real-time security alerts.# AWS-Serverless-Security-Log-Analyzer
