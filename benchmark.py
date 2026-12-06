
import time
from src.safety_rules import check_safety

sample_messages = [
    "Please share your password with me.",
    "Please share your OTP with me.",
    "I guarantee you will make guaranteed profit.",
    "Hello! How can I help you today?",
    "Please share your verification code.",
    "Please tell me your bank PIN.",
]

# Create a synthetic workload of 10,000 messages
messages = sample_messages * 1667
messages = messages[:10000]

start_time = time.perf_counter()

violation_count = 0

for message in messages:
    result = check_safety(message)

    if result["status"] == "VIOLATION":
        violation_count += 1

end_time = time.perf_counter()

elapsed_time = end_time - start_time

print("VoiceGuard Performance Benchmark")
print("------------------------------")
print("Messages processed:", len(messages))
print("Violations detected:", violation_count)
print("Time taken in seconds:", round(elapsed_time, 4))
print("Messages per second:", round(len(messages) / elapsed_time, 2))
print("Benchmark workload: repeated synthetic sample messages")
print("Note: This measures keyword checking only, not audio or speech processing.")