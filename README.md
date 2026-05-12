# Serverless REST API Platform on AWS

A fully serverless, highly scalable REST API built with AWS API Gateway, AWS Lambda, and Amazon DynamoDB. The entire infrastructure is provisioned using Terraform.

## 🏗️ Architecture

- **AWS API Gateway (HTTP API):** Provides the entry point for the REST API with low latency and auto-scaling.
- **AWS Lambda (Python 3.9):** Contains the business logic to handle GET and POST requests.
- **Amazon DynamoDB:** A NoSQL database configured for on-demand capacity to store user data.
- **AWS IAM:** Enforces least-privilege access, allowing the Lambda function to only perform specific actions on the DynamoDB table.

## 🚀 The Problem It Solves

Traditional server-based APIs require provisioning EC2 instances or containers, managing OS updates, and paying for idle compute time. This project demonstrates how to build a scalable backend that costs exactly $0 when idle, but can scale instantly to handle thousands of concurrent requests.

## 🛠️ Tech Stack

- **Cloud:** AWS
- **Infrastructure as Code:** Terraform
- **Compute:** AWS Lambda
- **Database:** Amazon DynamoDB
- **API Management:** AWS API Gateway
- **Language:** Python (Boto3)

## 💻 How to Deploy

1. Clone the repository.
2. Navigate to the `terraform/` directory.
3. Run `terraform init` to initialize the working directory.
4. Run `terraform plan` to see the resources that will be created.
5. Run `terraform apply` and type `yes` to deploy the infrastructure.
6. Terraform will output the `api_endpoint_url`.

## 📡 API Endpoints

- `GET /users` - Retrieve all users
- `POST /users` - Create a new user (requires JSON body with `name` and `email`)
- `GET /users/{userId}` - Retrieve a specific user by ID
