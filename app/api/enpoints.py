from fastapi import APIRouter, Depends,HTTPException
from sqlmodel import select, Session
import sqlmodel as sm
from app.db.database import getSession
from app.db.models import SummaryCache,User
from app.services.scraper import fetch_text_from_url
from app.services.summarizer import generate_summary
from app.schemas.user import UserRegisterRequest
from app.core.security import hash_password
import datetime
router = APIRouter()


@router.post("/user")
async def register_user(payload:UserRegisterRequest,db: Session = Depends(getSession)):
  """"Registers a new user into Summify System"""

  name_check_statement = sm.select(User).where(User.name == payload.name)
  existing_name = db.exec(name_check_statement).first()
  email_check_statement = sm.select(User).where(User.email == payload.email_id)
  existing_email = db.exec(email_check_statement).first()

  if existing_name:
    raise HTTPException(status_code=400, detail={
            "status": "failure",
            "message": "A user with same name already exists"
        })


  if existing_email:
    raise HTTPException(status_code=400, detail={
            "status": "failure",
            "message": "A user with same email already exists"
        })

  mobile_check_statement = sm.select(User).where(User.mobile_no == payload.mobile_no)
  mobile_check_statement = db.exec(mobile_check_statement).first()

  if mobile_check_statement:
    raise HTTPException(status_code=400, detail={
            "status": "failure",
            "message": "A user with same mobile already exists"
        })

  hashed_pwd = hash_password(payload.password)

  new_user = User(
    name=payload.name,
    age=payload.age,
    gender=payload.gender,
    mobile_no=payload.mobile_no,
    email=payload.email_id,
    hashed_password=hashed_pwd
  )

  try:
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
  except Exception as e:
    db.rollback()
    print(f"Database Error during Operation {e}")
    raise HTTPException(status_code= 500,detail = "Internal Server Error")

  return {
    "status": "success",
    "message" : "User registered successfully",
    "user" : {
      "id" : new_user.id,
      "name" : new_user.name,
      "email" : new_user.email
    }
  }



@router.post("/summarize")
async def summarize_content(url: str,db: Session = Depends(getSession)):

    statement = sm.select(SummaryCache).where(SummaryCache.url == url)
    cached_record = db.exec(statement).first()

    if cached_record:
      print(f"-------------[Cache HIT] Serving Summary from {url} from local DB --------")
      return {
        "url" : url,
        "summary" : cached_record,
        "cached" : True,
        "created_at" : cached_record.created_at
      }

    text = fetch_text_from_url(url)
    print("Fetched text:", text)  # Debugging line to check the fetched text
    if not text:
        return HTTPException(status_code=400, detail="Failed to fetch content from the provided URL.")
    summary = generate_summary(text)

    try:
      new_cache = SummaryCache(url=url,summary=summary,user_id=1,created_at=str(datetime.datetime.now()))
      db.add(new_cache)
      db.commit()
      db.refresh(new_cache)
      print(f"------[DATABSE] Successfully persisted the Summary for {url}---------")
    except Exception as e:
        print(f"Database persistence error: {e}")
    return {
        "data" : new_cache,
      }
