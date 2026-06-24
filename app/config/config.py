import datetime
import bcrypt
import jwt

DATABASE_URL="postgresql+asyncpg://postgres:foysal512003@localhost:5432/mydb"

ALGORITHM="HS256"
SECRET_KEY="ascd1234-foysal-jwt-secret-2026"

def encode_access_token(user_id:int,email:str):
    exp=datetime.datetime.now() + datetime.timedelta(hours=1)
    payload={"user_id":user_id,"email":email,"exp":exp}
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token


def decoded_access_token(token:str):
    decoded=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return decoded

def hash_password(password:str):
    salt=bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"),salt).decode("utf-8")

def verify_password(password:str,hashed_password:str):
    return bcrypt.checkpw(password.encode("utf-8"),hashed_password.encode("utf-8"))