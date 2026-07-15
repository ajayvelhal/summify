import bcrypt


# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password:str)-> str:
  password_bytes = password.encode('utf-8')
  salt = bcrypt.gensalt()
  hashed_password = bcrypt.hashpw(password_bytes, salt)
  print(f"------[HASHED PASSWORD] ${hashed_password} ------------")
  return hashed_password;


def verify_password(plain_password:str, hashed_password:str)-> bool:
  is_correct = pwd_context.verify(plain_password,hashed_password)
  print(f"------[VERIFY PASSWORD] {is_correct}-----------")
  return is_correct
