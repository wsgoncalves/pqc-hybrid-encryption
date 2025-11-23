from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
import json
from crypto.encryptor import HybridEncryptor

app = FastAPI()

class RequestData(BaseModel):
    data: str

@app.post("/encrypt")
def encrypt_message(request: RequestData):
    with open("policy/policy_pqc.json") as f:
        policy = json.load(f)

    encryptor = HybridEncryptor(policy)
    result = encryptor.encrypt(request.data)

    # colocar JSON identado
    json_string = json.dumps(result, indent=4)

    # Adicionar DUAS quebras de linha
    json_string = json_string + "\n\n"

    return PlainTextResponse(json_string, media_type="application/json")
