
# Closira AI Support Agent (Cerebras Powered)

## Overview
This project implements a multi-agent AI customer support system with:
- SOP-grounded responses
- Lead qualification
- Escalation detection
- Conversation summarization
- Hallucination reduction

## Architecture
User -> Router -> FAQ Agent -> Qualification Agent -> Escalation Agent -> Summary Agent

## Hallucination Reduction Strategy
1. Answers only from SOP JSON
2. Low temperature (0.2)
3. Escalate if data missing
4. Structured prompts
5. Deterministic workflow

## Installation
pip install -r requirements.txt

## Run
python app.py

## Environment Variables
CEREBRAS_API_KEY=your_key

## Folder Structure
agents/
data/
test_transcripts/
