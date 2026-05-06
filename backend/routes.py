from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models import Lead, Enquiry
from classifier import classify_intent
from rag import query_rag

router = APIRouter()

class MessageRequest(BaseModel):
    user_id: str
    message: str
    name: str = None
    phone: str = None

@router.post("/message")
def handle_message(req: MessageRequest, db: Session = Depends(get_db)):
    intent = classify_intent(req.message)

    if intent == "course_query":
        answer = query_rag(req.message)
        enquiry = Enquiry(question=req.message, answer=answer)
        db.add(enquiry)
        db.commit()
        return {"intent": intent, "reply": answer}

    elif intent == "lead_capture":
        lead = Lead(
            name=req.name or "Unknown",
            phone=req.phone or "Not provided",
            course_interest=req.message
        )
        db.add(lead)
        db.commit()
        reply = f"Thanks! We've captured your details and will contact you shortly."
        return {"intent": intent, "reply": reply}

    elif intent == "followup":
        reply = "We've noted your follow-up request. Our team will reach out within 24 hours."
        return {"intent": intent, "reply": reply}