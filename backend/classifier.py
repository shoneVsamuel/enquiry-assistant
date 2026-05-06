def classify_intent(message: str) -> str:
    message = message.lower()

    lead_keywords = ["enroll", "register", "sign up", "my name", "my number", 
                     "contact", "i am interested", "i want to join"]
    
    followup_keywords = ["follow up", "call me", "when will", "remind", 
                         "get back to me", "any update"]

    if any(word in message for word in lead_keywords):
        return "lead_capture"
    
    if any(word in message for word in followup_keywords):
        return "followup"
    
    return "course_query"   