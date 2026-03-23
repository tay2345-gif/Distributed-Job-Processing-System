import json
import os
import uuid
from decimal import Decimal

import boto3
from flask import Flask, jsonify, render_template

app = Flask(__name__)

REGION = os.environ.get("AWS_REGION", os.environ.get("AWS_DEFAULT_REGION", "us-east-1"))

sqs = boto3.client("sqs", region_name=REGION)
dynamodb = boto3.resource("dynamodb", region_name=REGION)

QUEUE_URL = os.environ.get("SQS_URL")
TABLE_NAME = os.environ.get("TABLE_NAME")

_table = None


def table():
    global _table
    if _table is None:
        if not TABLE_NAME:
            raise RuntimeError("TABLE_NAME is not set")
        _table = dynamodb.Table(TABLE_NAME)
    return _table


def _json_safe(obj):
    if isinstance(obj, list):
        return [_json_safe(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    return obj


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return "OK", 200


@app.route("/task", methods=["POST"])
def create_task():
    if not QUEUE_URL:
        return jsonify({"message": "SQS_URL is not configured"}), 503
    task_id = str(uuid.uuid4())
    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps({"id": task_id}),
    )
    return jsonify({"message": "Task submitted", "id": task_id})


@app.route("/tasks", methods=["GET"])
def get_tasks():
    response = table().scan()
    items = _json_safe(response.get("Items", []))
    return jsonify(items)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
