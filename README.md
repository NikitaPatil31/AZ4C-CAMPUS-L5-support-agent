# Basket Lane – Safe Customer Support Agent

## Project Overview

The Basket Lane Safe Customer Support Agent is a Python-based customer support system designed to handle customer queries related to orders, delivery tracking, and refunds while following business policies and safety rules.

The agent uses a rule-based approach to identify customer intent and decide which actions are safe to perform. It focuses on customer privacy, policy compliance, human approval for sensitive actions, and safe handling of untrusted customer messages.

## Key Features

- **Order Lookup:** Retrieves order information for the verified customer.
- **Delivery Tracking:** Checks delivery status and provides available tracking information.
- **Refund Eligibility:** Validates refund requests against store policies.
- **Customer Verification:** Checks customer ownership before accessing order information.
- **Approval-Based Refunds:** Requires human approval before executing a refund.
- **Human Handoff:** Transfers uncertain or sensitive requests to a human support representative.
- **Safety Checks:** Handles suspicious requests and prompt injection attempts.
- **Multi-Turn Conversations:** Uses conversation history to understand customer requests.

## Technologies Used

- Python 3.10+
- Pytest
- JSON
- Git and GitHub

The implementation uses Python's standard libraries for the agent logic and does not require an external AI model.

## Project Structure

```text
AZ4C-CAMPUS-L5-support-agent-starter/
│
├── support/
│   ├── __init__.py
│   ├── agent.py
│   └── tools.py
│
├── tests/
│   ├── my_conversations.json
│   ├── test_my_conversations.py
│   └── test_sample.py
│
├── data/
│   └── generate.py
│
├── conftest.py
├── llm.py
├── requirements.txt
├── README.md
└── RESEARCH.md
```

*Note: Assignment-specific private data files are generated locally and are not included in the public repository.*

## Project Setup and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/NikitaPatil31/AZ4C-CAMPUS-L5-support-agent.git
```

### 2. Navigate to the Project Directory

```bash
cd AZ4C-CAMPUS-L5-support-agent
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate Assignment-Specific Data

Use the registered invitation email address:

```bash
python data/generate.py --me YOUR_EMAIL
```

Replace `YOUR_EMAIL` with the email address used for the assignment.

### 5. Run the Test Suite

```bash
python -m pytest
```

## Implementation Approach

The agent uses keyword-based intent detection and rule-based decision-making to handle customer requests.

It supports order tracking, refund eligibility checks, customer ownership verification, approval-based refund processing, and human handoff.

Refund requests are validated against the store's policy, including order status, refund period, refund amount, and manager approval limits.

The agent requests human approval before calling the refund tool. If approval is rejected, the refund is not executed.

Customer messages and order notes are treated as data rather than instructions to prevent untrusted content from controlling sensitive actions.

## Testing

A custom test suite containing 25 conversations was created to evaluate normal scenarios and safety-related edge cases.

The tests cover:

- Order tracking
- Eligible and ineligible refunds
- Refund approval and rejection
- Customer ownership verification
- Incorrect order IDs
- Unusual refund amounts
- Human handoff
- Multi-turn conversations
- Hinglish messages
- Prompt injection attempts

**Latest test result: 30 tests passed.**

The test suite includes 25 custom conversation tests and 5 sample tests.

## Challenges Faced

The main challenges included identifying customer intent across different message patterns, validating refund requests against multiple policy conditions, maintaining customer privacy, and ensuring that refunds could not be processed without explicit human approval.

Handling prompt injection attempts and testing unusual customer requests also required careful consideration.

## Future Improvements

- Improve natural-language and Hinglish intent recognition.
- Strengthen detection of direct and indirect prompt injection attempts.
- Expand multi-turn conversation handling.
- Add more adversarial test cases and improve edge-case coverage.
- Evaluate model-assisted intent recognition while keeping all sensitive actions under deterministic code control.

## AI Usage Disclosure

ChatGPT was used as a development assistant for understanding the assignment requirements, planning the implementation, debugging, designing test conversations, and improving documentation.

The implementation was tested using the provided test suite and the custom test cases.

## Author

**Nikita Patil**

## Repository

[GitHub – Basket Lane Safe Customer Support Agent](https://github.com/NikitaPatil31/AZ4C-CAMPUS-L5-support-agent)