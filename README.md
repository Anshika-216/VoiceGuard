
# VoiceGuard – AI Voice Agent Safety & Compliance Monitor

**Candidate:** Anshika Chauhan  
**Problem ID:** 4  
**Problem Title:** AI Voice Agent Safety & Invariant Verification

## Problem

AI voice agents may produce unsafe or policy-violating messages. VoiceGuard is a prototype that checks agent transcript messages for selected safety violations and creates an audit report.

## Solution

VoiceGuard uses a rule-based keyword checker to detect:
- Password and PIN requests
- OTP and verification-code requests
- Financial guarantee statements

For each message, it returns:
- Safety status
- Violation category
- Matched keyword

The results are saved in a CSV audit report.

## Project Structure

- `main.py` – Processes sample messages and generates the audit report
- `safety_rules.py` – Contains the safety checking rules
- `benchmark.py` – Runs a synthetic performance benchmark
- `tests/test_safety.py` – Automated safety tests
- `audit_report.csv` – Sample audit output

## How to Run

Run the sample messages and generate the audit report:

```bash
python main.py
```

Run automated tests:

```bash
python -m unittest discover -s tests
```

Run the performance benchmark:

```bash
python benchmark.py
```

## Testing

The project includes 8 automated tests covering safety violations, safe messages, and result categories.

## Performance Benchmark

A synthetic workload of 10,000 messages was processed.

- Messages processed: 10,000
- Violations detected: 8,333
- Time taken: 0.009 seconds
- Throughput: approximately 1.11 million messages per second

This benchmark measures keyword checking on repeated synthetic messages in a local environment. It does not measure audio processing, speech recognition, or production-scale call handling.

## Limitations

VoiceGuard is a rule-based prototype. It detects configured keywords and phrases and may miss violations expressed using different wording. It is not a complete semantic safety model.
