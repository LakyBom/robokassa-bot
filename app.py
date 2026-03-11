from fastapi import FastAPI, Request
import hashlib
import requests
import os

app = FastAPI()

PASSWORD2 = os.getenv("ROBOKASSA_PASSWORD2")
BOT_TOKEN = os.getenv("BOT_TOKEN")

@app.post("/robokassa/result")
async def robokassa_result(request: Request):

    data = await request.form()

    out_sum = data.get("OutSum")
    inv_id = data.get("InvId")
    signature = data.get("SignatureValue")

    check = hashlib.md5(
        f"{out_sum}:{inv_id}:{PASSWORD2}".encode()
    ).hexdigest()

    if check.lower() == signature.lower():

        # говорим боту что оплата прошла
        requests.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            params={
                "chat_id": inv_id,
                "text": "PAYMENT_SUCCESS"
            }
        )

        return f"OK{inv_id}"

    return "bad sign"
