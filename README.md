JWT Signer & Verifier

A simple JWT Signer and Verifier built with Python and Streamlit.

This project demonstrates how JSON Web Tokens are created, signed, and verified using the HS256 algorithm.

Features
Generate JWTs using HS256
Add User ID and Role as JWT claims
Sign tokens using a secret key
Verify JWT signatures
Detect invalid signatures
Detect expired tokens
Detect malformed JWTs
Display decoded JWT payload
Password-style secret key inputs
Tech Stack
Python
Streamlit
PyJWT
HS256
JSON Web Tokens


How JWT Works

A JWT consists of three parts:

Header.Payload.Signature

The Header contains information about the token and signing algorithm.

The Payload contains claims such as User ID and Role.

The Signature is generated using the encoded Header, encoded Payload, secret key, and selected signing algorithm.

Header + Payload + Secret Key
              ↓
            HS256
              ↓
          Signature
              ↓
Header.Payload.Signature

During verification, the application uses the secret key to calculate the expected signature again and compares it with the signature contained in the JWT.

JWT + Secret Key
       ↓
 Verify Signature
       ↓
 ┌─────┴─────┐
 ↓           ↓
Valid      Invalid


Screenshots
## Screenshots

### JWT Generation

![JWT Generation](assets/screenshot1.png)

### JWT Verification

![JWT Verification](assets/screenshot2.png)

JWT Generation

JWT Verification

Project Structure
jwt-auth/
│
├── app.py
├── jwt_experiment.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── assets/
    ├── screenshot1.png
    └── screenshot2.png
Running Locally
1. Clone the repository
git clone https://github.com/ShivanshPokhriyal/jwt-auth.git
2. Navigate to the project
cd jwt-auth
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment

Windows:

venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
6. Run the application
streamlit run app.py
Example

A user can enter:

User ID: 123
Role: user
Secret Key: a strong secret key

The application generates a JWT containing claims similar to:

{
  "user_id": "123",
  "role": "user"
}

The generated JWT can then be verified using the same secret key.

Using a different secret key or modifying the token causes signature verification to fail.

Security Notes
JWT Header and Payload are Base64URL-encoded, not encrypted.
Anyone who possesses a JWT can decode its Header and Payload.
The secret key must remain private.
Use a strong, sufficiently long secret key for HS256.
Secrets should not be hard-coded in production applications.
Production applications should store secrets using environment variables or a dedicated secret-management system.
Learning Outcomes

Through this project, I learned:

JWT structure
JWT Header, Payload, and Signature
Base64URL encoding
HS256 and HMAC-based signing
Secret keys and signature verification
JWT tampering detection
JWT claims
Python exception handling
Using PyJWT
Building a Streamlit JWT authentication demonstration