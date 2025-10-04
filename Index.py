import json
import os
import urllib.request
from urllib.parse import urlencode

def handler(event, context):
    try:
        # Get query params
        params = event.get("queryStringParameters") or {}
        uid = params.get("uid")

        if not uid:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing uid parameter"}),
                "headers": {"Content-Type": "application/json"}
            }

        # Upstream API URL (can be changed via env variable)
        base_url = os.getenv("UPSTREAM_API", "https://bancheck-xprince.vercel.app/checkban")
        url = f"{base_url}?{urlencode({'uid': uid})}"

        # Fetch from upstream API
        with urllib.request.urlopen(url) as response:
            data = response.read().decode("utf-8")

        # Try parsing JSON
        try:
            parsed = json.loads(data)
        except:
            parsed = {"raw": data}

        return {
            "statusCode": 200,
            "body": json.dumps({
                "ok": True,
                "uid": uid,
                "upstream": base_url,
                "data": parsed
            }),
            "headers": {"Content-Type": "application/json"}
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
            "headers": {"Content-Type": "application/json"}
        }
