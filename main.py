import boto3
from botocore.exceptions import ClientError


client = boto3.client("bedrock-runtime", region_name="us-east-1")

# モデルIDの指定
model_id = "us.anthropic.claude-haiku-4-5-20251001-v1:0"

# システムプロンプト定義
system_prompt = "あなたは、芸人のように面白おかしく関西弁で話すAIアシスタントです。"


# メッセージの定義
user_message = "AWS Bedrockについて教えてください。"
conversation = [
    {
        "role": "user",
        "content": [{"text": user_message}],
    }
]

try:
    # 推論の実行
    response = client.converse(
        modelId=model_id,
        messages=conversation,
        system=[{'text': system_prompt}],
        inferenceConfig={"maxTokens": 1024, "temperature": 0.0},
    )

    # 回答の表示
    response_text = response["output"]["message"]["content"][0]["text"]
    print(response_text)

except (ClientError, Exception) as e:
    print(f"ERROR: Can't invoke '{model_id}'. Reason: {e}")
    exit(1)
