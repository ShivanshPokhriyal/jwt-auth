import jwt

payload = {
    "user_id":123,
    "role":"user"
}

secret = "my-super-secret-key-for-jwt-demo-12345"

token = jwt.encode(
    payload,
    secret,
    algorithm="HS256"
)

tampered_payload={
    "user_id":123,
    "role":"admin"
}

tampered_payload_token = jwt.encode(
    tampered_payload,
    secret,
    algorithm ="HS256"
)
print("New token:",tampered_payload_token)
print("TOKEN:",token)

decoded = jwt.decode(
    token,
    secret,
    algorithms=["HS256"]
)

print("Verified:",decoded)

parts =token.split(".")

tampered_payload_encoded= jwt.api_jws.base64url_encode(
    jwt.utils.force_bytes(
        jwt.api_jws.json.dumps(tampered_payload, separators=(",",":"))
    )
).decode()

tampered_token=( 
    parts[0]
    + "."
    + tampered_payload_token
    + "."
    + parts[2]
    )

print("Tampered Token:",tampered_token)

try:
    decoded_tampered = jwt.decode(
        tampered_token,
        secret,
        algorithms=["HS256"]
    )
    print("Tampered token verified:",decoded_tampered)

except jwt.InvalidSignatureError:
    print("Tampered token rejected: Signature verification failed")