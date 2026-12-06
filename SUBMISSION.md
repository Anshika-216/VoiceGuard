# VoiceGuard – Submission

**Candidate Name:** Anshika Chauhan  
**Roll Number:** 23BCE11523  
**Problem ID:** 4  
**Problem Title:** AI Voice Agent Safety & Invariant Verification

## 1. Problem Definition

AI voice agents can produce unsafe or policy-violating messages. Monitoring large numbers of calls requires automated checks and auditable results.

## 2. Solution and Use Case

VoiceGuard is a prototype that checks transcript messages for selected safety violations. It identifies password/PIN requests, OTP or verification-code requests, and financial guarantee statements.

Each message is classified as SAFE or VIOLATION. The result includes a violation category and matched keyword. Results are exported to a CSV audit report.

## 3. Architecture and Algorithm

The system contains:
- `main.py`: processes sample messages and writes the CSV report
- `safety_rules.py`: applies rule-based keyword checks
- `benchmark.py`: measures keyword-checking performance
- `tests/test_safety.py`: verifies expected safety results

Messages are converted to lowercase and checked against configured keyword groups. The first matching rule returns a violation result; otherwise, the message is marked SAFE.

## 4. Invariants and Edge Cases

- Every processed message returns a status, category, and matched keyword.
- A detected configured violation must return VIOLATION.
- A message with no configured match returns SAFE.
- Automated tests cover selected violation types and safe messages.

The prototype uses substring matching, so it may produce false positives or miss differently worded violations.

## 5. Benchmark

A synthetic workload of 10,000 repeated sample messages was tested locally using Python 3.14 on Windows.

The measured run processed 10,000 messages, detected 8,333 violations, and reported approximately 1.11 million messages per second. This measures only keyword checking, not audio processing, speech recognition, or production call handling.

## 6. Scalability and Limitations

The checker is lightweight and can be run independently across batches of transcript messages. A production system would require streaming ingestion, distributed workers, persistent storage, monitoring, and more advanced semantic checks. The current benchmark does not demonstrate production-scale capacity.

## 7. AI Assistance Log

AI assistance was used for implementation guidance, test writing, documentation, and debugging. During development, the checker’s return format was changed to a dictionary, requiring the tests to be updated to inspect dictionary fields. The tests were run again to verify the corrected behavior.