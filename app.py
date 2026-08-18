import streamlit as st
import jwt

st.set_page_config(page_title="JWT Signer and Verifier")

st.title("JWT Signer and Verifier")
st.write("Create and verify JWTs using HS256")

st.subheader("Generate JWT")

user_id=st.text_input("User ID",value="123")
role= st.text_input("Role",value="user")

secret=st.text_input(
    "Secret Key",
    value="password",
    help="Use a long, random secret key. For HS256, use at least 32 bytes."
    )
st.caption("Use a strong secret key (at least 32 bytes). Keep it private.")

if st.button("Generate JWT",type="primary"):
    payload ={
        "user_id":user_id,
        "role":role
    }

    token = jwt.encode(
        payload,
        secret,
        algorithm="HS256"
    )

    st.success("JWT Generated")
    st.code(token)

st.subheader("Verify JWT")

token_to_verify = st.text_area("Paste JWT Token")
verify_secret = st.text_input("Secret Key for Verification",type="password")

if st.button("Verify JWT"):
    try:
        decoded =jwt.decode(
            token_to_verify,
            verify_secret,
            algorithms=["HS256"]
        )
        st.success("Signature Verified")
        st.json(decoded)

    except jwt.InvalidSignatureError:
        st.error("Invalid Signature")

    except jwt.ExpiredSignatureError:
        st.error("Token is expired")

    except jwt.DecodeError:
        st.error("Invalid JWT")

    except Exception as e:
        st.error(f"Verification failed: {e}")
    