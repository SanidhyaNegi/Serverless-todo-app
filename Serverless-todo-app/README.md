# 🚀 Serverless ToDo App on AWS

A **cloud-native, serverless REST API** built using **AWS Free Tier services**.  
This project demonstrates real-world backend engineering skills using **API Gateway, AWS Lambda, and DynamoDB**.

---

## 🧠 Project Overview

The Serverless ToDo App provides a simple RESTful API to manage tasks.  
It follows modern **serverless architecture principles** such as scalability, security, and cost efficiency.

---

## 🏗️ Architecture

```
Client (Browser / Postman)
        |
        | HTTPS (TLS 1.2)
        v
Amazon API Gateway (REST API)
        |
        v
AWS Lambda (TodoFunction)
        |
        v
Amazon DynamoDB (TodoTable)
```

📄 Detailed architecture: `docs/architecture.md`

---

## ☁️ AWS Services Used

| Service | Purpose |
|------|------|
| Amazon API Gateway | Exposes REST API endpoints |
| AWS Lambda | Handles business logic |
| Amazon DynamoDB | Stores ToDo items |
| AWS IAM | Access control & permissions |
| Amazon CloudWatch | Logs & monitoring |

---

## ✨ Features

- Create a new task
- Fetch all tasks
- Update task status
- Delete a task
- Fully serverless & auto-scaled
- Secure HTTPS communication
- Free Tier friendly

---

## 📂 DynamoDB Table Schema

| Attribute | Type | Description |
|--------|------|------------|
| taskId | String (PK) | Unique task identifier |
| task | String | Task description |
| status | String | pending / completed |

---

## 🔐 Security Implementation

- HTTPS enforced by API Gateway
- TLS 1.2 security policy
- IAM role with least-privilege access
- API Gateway resource policies (optional)
- CloudWatch logging enabled

---

## 🔗 API Endpoints

### ➕ Create Task
**POST** `/todos`
```json
{
  "task": "Learn AWS Serverless"
}
```

---

### 📥 Get All Tasks
**GET** `/todos`

---

### ✏️ Update Task
**PUT** `/todos`
```json
{
  "taskId": "uuid",
  "status": "completed"
}
```

---

### ❌ Delete Task
**DELETE** `/todos`
```json
{
  "taskId": "uuid"
}
```

---

## 🧪 Testing

- API Gateway Test Console
- Postman / Curl
- DynamoDB table validation
- CloudWatch Logs for debugging

---

## 💰 Cost & Free Tier

This project runs entirely within **AWS Free Tier limits**:
- Lambda: 1M requests/month
- API Gateway: 1M calls/month
- DynamoDB: 25GB storage

No EC2 or always-on resources used.

---

## 📚 Learning Outcomes

- Serverless architecture design
- REST API development
- AWS Lambda event handling
- DynamoDB CRUD operations
- API security & TLS
- Cloud monitoring & logging

---

## 🚀 Future Enhancements

- Amazon Cognito authentication
- React frontend integration
- Infrastructure as Code (Terraform)
- API request validation
- CI/CD pipeline

---

## 👨‍💻 Author

**Sanidhya Negi**  
B.Tech Computer Science Engineering  
Aspiring Cloud Engineer  

📍 Dehradun, India
---
## ⭐ If you like this project
Give it a ⭐ on GitHub and feel free to fork!
