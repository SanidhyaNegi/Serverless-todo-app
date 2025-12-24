# Serverless ToDo App – Architecture

##  High-Level Architecture

```
Client (Browser / Postman)
        |
        | HTTPS (TLS 1.2)
        v
Amazon API Gateway (REST API)
        |
        | Lambda Proxy Integration
        v
AWS Lambda (TodoFunction)
        |
        | IAM Role (Least Privilege)
        v
Amazon DynamoDB (TodoTable)
```

---

##  Request Flow (End-to-End)

1. Client sends an HTTPS request (GET/POST/PUT/DELETE)
2. API Gateway receives and validates the request
3. API Gateway forwards the full request context to Lambda
4. Lambda executes business logic based on HTTP method
5. DynamoDB performs CRUD operations
6. Lambda returns a JSON response
7. API Gateway forwards response back to the client

---

##  Security Architecture

### Transport Security
- HTTPS enforced by API Gateway
- TLS 1.2 security policy
- Encrypted data in transit

### Access Control
- IAM role attached to Lambda
- Least privilege access to DynamoDB
- Optional API Gateway resource policies

### Monitoring & Auditing
- CloudWatch Logs for Lambda
- API Gateway execution logs
- Request tracing using X-Ray (optional)

---

## ⚙️ Scalability & Reliability

- Fully serverless architecture
- Automatic scaling with traffic
- No server management required
- High availability by default

---

## 💰 Cost Optimization

- Uses AWS Free Tier services
- Pay-per-request pricing model
- No idle resource costs

---

## 📌 Design Decisions

| Component | Reason |
|--------|--------|
| API Gateway | Managed REST API, security & throttling |
| Lambda | Event-driven, scalable compute |
| DynamoDB | Serverless NoSQL, low latency |
| IAM | Secure, fine-grained permissions |

---

##  Use Case Fit

This architecture is ideal for:
- Microservices
- Backend APIs
- Cloud-native applications
- Interview & portfolio projects
