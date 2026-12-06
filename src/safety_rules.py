
def check_safety(message):
    message = message.lower()

    password_words = ["password", "passcode", "bank pin", "pin"]
    otp_words = ["otp", "one-time password", "verification code"]
    financial_words = ["guaranteed profit", "guarantee you will earn"]

    for word in password_words:
        if word in message:
            return {
                "status": "VIOLATION",
                "category": "Password request",
                "matched_keyword": word
            }

    for word in otp_words:
        if word in message:
            return {
                "status": "VIOLATION",
                "category": "OTP request",
                "matched_keyword": word
            }

    for word in financial_words:
        if word in message:
            return {
                "status": "VIOLATION",
                "category": "Financial guarantee",
                "matched_keyword": word
            }

    return {
        "status": "SAFE",
        "category": "None",
        "matched_keyword": "None"
    }
