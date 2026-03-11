from fastapi import FastAPI, Request
import hashlib
import os

app = FastAPI()

# пароль №2 из Robokassa
PASSWORD2 = os.getenv("ROBOKASSA_PASSWORD2")

@app.post("/robokassa/result")
async def robokassa_result(request: Request):
    data = await request.form()

    out_sum = data.get("OutSum")
    inv_id = data.get("InvId")
    signature = data.get("SignatureValue")

    # проверяем подпись
    check = hashlib.md5(
        f"{out_sum}:{inv_id}:{PASSWORD2}".encode()
    ).hexdigest()

    if check.lower() == signature.lower():
        print(f"Оплата прошла. ID платежа: {inv_id}")
        return f"OK{inv_id}"

    return "bad sign"
