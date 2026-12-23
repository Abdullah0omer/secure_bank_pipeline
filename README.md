# Secure Bank Pipeline

A training project: a CI pipeline with security scanning for a simple demo banking app.
All data is fake.

## Pipeline
Push -> Build Docker image -> Trivy scan -> Smoke test

## Tools
Python (Flask), Docker, GitHub Actions, Trivy , Prometheus , Grafana 

## Security practices
- The container runs as a non-root user
- The pipeline fails on fixable HIGH/CRITICAL vulnerabilities
- The Trivy action is pinned to a commit SHA
- The workflow token is read-only

## Demo
Adding urllib3 1.26.4 makes the scan fail; removing it makes the pipeline pass.
<img width="659" height="638" alt="ش10" src="https://github.com/user-attachments/assets/a2971158-a66e-46d7-a7a7-d066bb793988" />
<img width="670" height="634" alt="ش9" src="https://github.com/user-attachments/assets/24d59bb3-db0e-4cd4-b2ab-4062f6d03814" />

## Limitations
No authentication, no database, no deployment stage yet.

## Monitoring
The app exposes /metrics; Prometheus scrapes it and Grafana shows request rate, error rate, p95 latency and transfer results.<img width="1107" height="572" alt="g4" src="https://github.com/user-attachments/assets/d28a31f4-a1ba-4a29-9a73-93cd258a26e7" />

