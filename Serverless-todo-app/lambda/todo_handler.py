import json
import uuid
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("TodoTable")

def lambda_handler(event, context):
    http_method = event.get("httpMethod")

    try:
        if http_method == "POST":
            body = json.loads(event["body"])
            task_id = str(uuid.uuid4())

            table.put_item(
                Item={
                    "taskId": task_id,
                    "task": body["task"],
                    "status": "pending"
                }
            )

            return response(201, {
                "message": "Task created",
                "taskId": task_id
            })

        elif http_method == "GET":
            data = table.scan()
            return response(200, data["Items"])

        elif http_method == "PUT":
            body = json.loads(event["body"])

            table.update_item(
                Key={"taskId": body["taskId"]},
                UpdateExpression="SET #s = :s",
                ExpressionAttributeNames={"#s": "status"},
                ExpressionAttributeValues={":s": body["status"]}
            )

            return response(200, {"message": "Task updated"})

        elif http_method == "DELETE":
            body = json.loads(event["body"])

            table.delete_item(
                Key={"taskId": body["taskId"]}
            )

            return response(200, {"message": "Task deleted"})

        else:
            return response(405, {"message": "Method not allowed"})

    except Exception as e:
        return response(500, {"error": str(e)})

def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }
