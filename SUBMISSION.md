# VoiceGuard – Submission

**Problem ID:** 4 – AI Voice Agent Safety & Invariant Verification  
**Candidate Name:** Anshika Chauhan  
**Institution:** VIT Bhopal University  
**Roll Number:** 23BCE11523  
**GitHub URL:** https://github.com/Anshika-216/VoiceGuard  
**Target Commit Hash:** Final frozen commit SHA provided in submission metadata

## 1. Problem Definition

AI voice agents may produce unsafe or policy-violating messages. VoiceGuard demonstrates automated auditing of transcript text for selected safety violations and produces structured results for review.

## 2. Solution Approach and Use Case

VoiceGuard checks transcript messages for password/PIN requests, OTP or verification-code requests, and financial guarantee statements. Each message is classified as SAFE or VIOLATION with a category and matched keyword, then exported to CSV.

A rule-based approach was selected because it is lightweight, explainable, and requires no external model or service. Its tradeoff is limited semantic understanding and possible false positives or missed paraphrases.

## 3. UI

No graphical user interface is included. The prototype uses a command-line interface and generates `audit_report.csv` for inspection.

## 4. System Architecture and Technical Approach

The project is organized into:
- `main.py` – processes sample transcript messages and writes the audit report
- `src/safety_rules.py` – contains modular safety rules and classification logic
- `benchmark.py` – measures repeated synthetic text-checking performance
- `tests/test_safety.py` – automated unit tests

Messages are normalized to lowercase and checked against configured keyword groups. The first matching rule returns a violation; otherwise, the message is marked SAFE. The implementation uses Python standard-library functionality.

## 5. Invariants, Concurrency, and Edge Conditions

- Every processed message returns a status, category, and matched keyword.
- A configured match must be classified as VIOLATION.
- A message with no configured match is classified as SAFE.
- The CSV report records the result for each processed sample.
- Eight automated tests cover selected violation types, safe messages, and result fields.

The current implementation is single-process and does not implement concurrent workers or shared-state coordination. For parallel deployment, workers could process independent message batches and write through a coordinated storage layer. Substring matching can flag benign text and miss differently worded violations.

## 6. Empirical Benchmark

Environment: Windows, Python 3.14. A synthetic workload of 10,000 repeated messages was processed locally.

One recorded run detected 8,333 violations in 0.0086 seconds, approximately 1.16 million messages per second. Timing varies between runs. This measures keyword checking only—not audio, speech recognition, network overhead, or production call handling.

## 7. Tradeoffs and Scalability Limits

The prototype is simple, fast, and explainable, but relies on configured phrases and has limited coverage. At 10× workload, input ingestion, report writing, and storage could become bottlenecks. A production design could use streaming queues, multiple stateless workers, batched writes, persistent storage, and semantic safety models. The current benchmark does not establish production-scale capacity.

## 8. Mandatory AI Assistance Audit Log

ChatGPT was used for implementation guidance, test development, debugging, and documentation. During development, the safety module was moved into `src/`, but the benchmark import initially referenced the old module location. Running the benchmark exposed a `ModuleNotFoundError`; the import was corrected to `from src.safety_rules import check_safety`, and the benchmark then ran successfully. The unit tests and sample program were rerun to verify the changes.
