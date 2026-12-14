

import json
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def respuesta(codigo, datos):
    return {
        "statusCode": codigo,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(datos),
    }


def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}

    op = params.get("op")

    if op not in ("+", "-"):
        return respuesta(400, {"error": "Usa op=+ u op=-"})

    try:
        op1 = int(params["op1"])
        op2 = int(params["op2"])
    except (KeyError, ValueError, TypeError):
        return respuesta(400, {"error": "op1 y op2 deben ser enteros"})

    res = op1 + op2 if op == "+" else op1 - op2

    logger.info("operacion=%s res=%s", op, res)

    return respuesta(200, {"res": res})