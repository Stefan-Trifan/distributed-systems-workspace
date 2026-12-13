import json, os, uuid, re
import boto3
from botocore.config import Config

bucket = os.environ["BUCKET"]
s3 = boto3.client("s3", config=Config(signature_version="s3v4"))

def respuesta(status, datos):
    return {"statusCode": status,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(datos)}

def lambda_handler(event, context):
    p = event.get("queryStringParameters") or {}
    accion = p.get("accion")
    if accion == "upload":
        nombre = p.get("nombre", "")
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,100}", nombre):
            return respuesta(400, {"error": "Nombre no valido"})
        key = "uploads/" + uuid.uuid4().hex + "-" + nombre
        metodo = "put_object"
    elif accion == "download":
        key = p.get("key", "")
        if not re.fullmatch(r"uploads/[a-f0-9]{32}-[A-Za-z0-9._-]{1,100}", key):
            return respuesta(400, {"error": "Clave no valida"})
        metodo = "get_object"
    else:
        return respuesta(400, {"error": "Accion no valida"})
    url = s3.generate_presigned_url(
        metodo, Params={"Bucket": bucket, "Key": key},
        ExpiresIn=120)
    return respuesta(200, {"url": url, "key": key})