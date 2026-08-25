# Policy-Driven Approval Agent

## Overview

The Policy-Driven Approval Agent is a configurable expense approval system that evaluates expense claims against business rules and provides transparent, explainable decisions.

The system can:

- Automatically approve eligible expenses
- Escalate high-value expenses
- Send unmatched expenses for manual review
- Explain why each decision was made
- Identify the business rule applied
- Maintain an audit trail of processed claims
- Evaluate multiple expense claims in batch

## Technology Stack

- Python 3.13
- Streamlit
- Pandas
- JSON

## Architecture

User
↓
Streamlit Interface
↓
Rule Evaluation Engine
↓
Configurable Business Rules
↓
Decision
↓
Explanation + Audit Trail

## Project Structure

```text
policy-approval-agent/
│
├── app.py
├── rules.json
├── claims.json
├── README.md
└── requirements.txt