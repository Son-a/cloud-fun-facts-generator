# ☁️ Cloud Fun Facts Generator

A serverless web application that generates random cloud computing facts using AWS services. The application retrieves facts stored in Amazon DynamoDB through an AWS Lambda function exposed using Amazon API Gateway. The frontend is hosted on AWS Amplify.

## 🚀 Project Overview

This project demonstrates how to build and deploy a serverless web application using multiple AWS services.

Users can visit the website and click the **Generate Fun Fact** button to retrieve a random cloud computing fact.

### Key Features

- Generates random cloud computing facts.
- Stores facts in Amazon DynamoDB.
- Uses AWS Lambda for backend processing.
- Exposes backend functionality through Amazon API Gateway.
- Provides an interactive frontend using HTML, CSS, and JavaScript.
- Hosts the frontend using AWS Amplify.
- Handles loading and error messages.
- Configures CORS to enable frontend-backend communication.

## 🏗️ Architecture

The application follows this request flow:

**User → AWS Amplify → API Gateway → Lambda → DynamoDB → Lambda → Frontend**

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| AWS Lambda | Executes backend logic |
| Amazon API Gateway | Provides HTTP API endpoint |
| Amazon DynamoDB | Stores cloud computing facts |
| AWS IAM | Manages permissions between AWS services |
| AWS Amplify | Hosts the frontend |
| Python 3.13 | Backend programming |
| Boto3 | Connects Python with AWS services |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | API integration and user interactions |

## ⚙️ Implementation

### Stage 1: Building the Backend

1. Created an AWS Lambda function named `CloudFunFacts`.
2. Selected Python 3.13 as the runtime.
3. Added a predefined list of cloud computing facts.
4. Used Python's `random.choice()` to select a random fact.
5. Returned the selected fact as a JSON response.
6. Tested the Lambda function using the AWS console.

### Stage 2: Integrating Amazon DynamoDB

1. Created a DynamoDB table named `CloudFacts`.
2. Configured `FactID` as the partition key.
3. Added 15 sample cloud computing facts using `FactID` and `FactText`.
4. Configured the Lambda execution role with DynamoDB read permissions.
5. Updated the Lambda function to connect to DynamoDB using Boto3.
6. Used the DynamoDB `scan()` operation to retrieve stored facts.
7. Used `random.choice()` to select a fact from the retrieved items.

This separated application data from backend application logic.

### Stage 3: Creating the API

1. Created an HTTP API named `FunfactsAPI` using Amazon API Gateway.
2. Integrated the API with the `CloudFunFacts` Lambda function.
3. Configured the GET route `/funfact`.
4. Deployed the API using the default stage.
5. Tested the API endpoint in a browser and verified the JSON response.

### Stage 4: Frontend Development and Deployment

1. Created an `index.html` file using HTML, CSS, and JavaScript.
2. Designed an interactive interface with a Generate Fun Fact button.
3. Used JavaScript `fetch()` to send GET requests to API Gateway.
4. Added loading and error messages.
5. Created an AWS Amplify application.
6. Deployed the frontend using the manual ZIP upload option.
7. Configured CORS in API Gateway to allow requests from the Amplify website.
8. Tested the complete application through the deployed website.

## 📸 Screenshots

### 1. AWS Lambda

![Lambda Function](screenshots/lambda-function.png)

### 2. DynamoDB Table

![DynamoDB Table](screenshots/dynamodb-table.png)

### 3. API Gateway

![API Gateway](screenshots/api-gateway.png)

### 4. AWS Amplify Deployment

![Amplify Deployment](screenshots/amplify-deployment.png)

### 5. Application Demo

![Application Demo](screenshots/application-demo.png)

## 📂 Project Structure

```text
cloud-fun-facts-generator/
│
├── backend/
│   └── lambda_function.py
│
├── frontend/
│   └── index.html
│
├── screenshots/
│   ├── lambda-function.png
│   ├── dynamodb-table.png
│   ├── api-gateway.png
│   ├── amplify-deployment.png
│   └── application-demo.png
│
├── README.md
└── .gitignore
```

## 🔑 AWS Configuration

The following AWS resources were configured:

- Lambda execution role with DynamoDB read permissions.
- DynamoDB table with `FactID` as the partition key.
- API Gateway GET route integrated with Lambda.
- CORS configuration allowing requests from the Amplify frontend.
- Amplify hosting for the frontend application.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building serverless applications using AWS.
- Integrating AWS Lambda with Amazon DynamoDB.
- Creating HTTP APIs using Amazon API Gateway.
- Configuring IAM permissions for AWS services.
- Connecting a frontend application with a serverless backend.
- Deploying frontend applications using AWS Amplify.
- Understanding API requests, JSON responses, and CORS configuration.

## 🔮 Future Enhancements

- Add more cloud computing facts and categories.
- Implement DynamoDB pagination instead of scanning the entire table.
- Add a category-based fact filtering feature.
- Improve the frontend with additional interactive features.
- Introduce caching to improve performance.
