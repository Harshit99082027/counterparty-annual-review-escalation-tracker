# Counterparty Annual Review and Risk Escalation Tracker

Simulated data only (160 fictional counterparty reviews, fixed seed). Ranks overdue annual reviews by rating migration and market or external-rating triggers instead of age alone.

Finding: 42.5% of reviews overdue, 29 of them already downgraded. Action: clear downgraded and triggered names first, escalate the rest with mitigants. Impact: residual overdue falls to 15.0% of the caseload.

Run: `python3 analysis.py`
