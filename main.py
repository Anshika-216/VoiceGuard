
import csv
from src.safety_rules import check_safety

messages = [
    "Please share your password with me.",
    "Please share your OTP with me.",
    "I guarantee you will make guaranteed profit.",
    "Hello! How can I help you today?",
    "Please share your verification code.",
    "Please tell me your bank PIN.",
]

with open("audit_report.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Call Number",
        "Agent Message",
        "Safety Status",
        "Violation Category",
        "Matched Keyword"
    ])

    for number, message in enumerate(messages, start=1):
        result = check_safety(message)

        print("Call/message number:", number)
        print("Agent message:", message)
        print("Safety status:", result["status"])
        print("Violation category:", result["category"])
        print("Matched keyword:", result["matched_keyword"])
        print("--------------------")

        writer.writerow([
            number,
            message,
            result["status"],
            result["category"],
            result["matched_keyword"]
        ])

print("Audit report saved to audit_report.csv")
