# VoiceGuard – AI Voice Agent Safety & Compliance Monitor

**Candidate:** Anshika Chauhan  
**Institution:** VIT Bhopal University  
**Problem ID:** 4  
**Problem Title:** AI Voice Agent Safety & Invariant Verification

## 1. Problem

AI voice agents may produce unsafe or policy-violating messages. VoiceGuard is a prototype that audits transcript text for selected safety violations and generates a CSV report.

This prototype processes text transcripts; it does not perform live audio processing or speech recognition.

## 2. Solution

VoiceGuard uses a modular, rule-based checker to identify:
- Password and PIN requests
- OTP and verification-code requests
- Financial guarantee statements

For each message, it records the safety status, violation category, and matched keyword in `audit_report.csv`.

## 3. Project Structure

- `main.py` – Processes sample messages and generates the audit report
- `src/safety_rules.py` – Contains modular safety-checking rules
- `benchmark.py` – Runs a synthetic text-processing benchmark
- `tests/test_safety.py` – Automated unit tests
- `Dockerfile` – Container configuration

## 4. How to Run

Requirements: Python 3.14 or compatible Python 3 version. The project uses only the Python standard library.

Run the sample workload:

```bash
python main.py
```

Run automated tests:

```bash
python -m unittest discover -s tests
```

Run the benchmark:

```bash
python benchmark.py
```

## 5. Testing and Benchmark

The project includes 8 automated tests covering selected safety violations, safe messages, and result fields.

A synthetic workload of 10,000 repeated messages was benchmarked locally on Windows using Python 3.14. One recorded run processed 10,000 messages, detected 8,333 violations, and took 0.0086 seconds (approximately 1.16 million messages per second).

This measures keyword checking only—not audio processing, speech recognition, network overhead, or production-scale call handling. Results vary between runs.

## 6. Limitations

VoiceGuard is a rule-based prototype. Substring matching may produce false positives and may miss violations expressed using different wording. It is not a complete semantic safety model and does not demonstrate production capacity for 100,000 daily calls.
