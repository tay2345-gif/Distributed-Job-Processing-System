import json
import os
import sys
import time
import traceback

import boto3

REGION = os.environ.get("AWS_REGION", os.environ.get("AWS_DEFAULT_REGION", "us-east-1"))

sqs = boto3.client("sqs", region_name=REGION)
dynamodb = boto3.resource("dynamodb", region_name=REGION)

QUEUE_URL = os.environ.get("SQS_URL")
TABLE_NAME = os.environ.get("TABLE_NAME")


def _require_env():
    missing = [k for k, v in (("SQS_URL", QUEUE_URL), ("TABLE_NAME", TABLE_NAME)) if not v]
    if missing:
        print(f"ERROR: missing environment variables: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)


table = None


def _table():
    global table
    if table is None:
        table = dynamodb.Table(TABLE_NAME)
    return table


def process_messages():
    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=10,
    )

    messages = response.get("Messages", [])

    for msg in messages:
        body = json.loads(msg["Body"])
        task_id = body["id"]
        print(f"Processing task {task_id}")

        time.sleep(2)

        _table().put_item(
            Item={
                "id": task_id,
                "status": "completed",
                "timestamp": int(time.time()),
            }
        )

        sqs.delete_message(
            QueueUrl=QUEUE_URL,
            ReceiptHandle=msg["ReceiptHandle"],
        )


def main():
    _require_env()
    while True:
        try:
            process_messages()
        except Exception:
            traceback.print_exc(file=sys.stderr)
        time.sleep(5)


if __name__ == "__main__":
    main()
