# Basket Lane – Safe Customer Support Agent

## Project Overview

The Basket Lane Safe Customer Support Agent is a Python-based customer support system designed to handle customer queries related to orders, delivery tracking, and refunds while following business policies and safety rules.

The agent uses a rule-based approach to identify customer intent and determine which actions are safe to perform. It focuses on customer privacy, policy compliance, human approval for sensitive actions, and safe handling of untrusted customer messages.

The main objective is to provide reliable customer support while preventing unauthorized access to order information and unauthorized refund processing.

## Key Features

- **Order Lookup:** Retrieves order information belonging to the verified customer.
- **Delivery Tracking:** Checks delivery status and provides available tracking information.
- **Refund Eligibility:** Validates refund requests against store policies.
- **Customer Verification:** Checks customer ownership before accessing order information.
- **Approval-Based Refunds:** Requires human approval before executing a refund.
- **Human Handoff:** Transfers uncertain or sensitive requests to a human support representative.
- **Safety Checks:** Handles suspicious requests and prompt injection attempts.
- **Duplicate Refund Prevention:** Prevents repeated refund processing for the same approved request.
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

### 3. Create and Activate a Virtual Environment (Optional)

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate Assignment-Specific Data

Use the registered invitation email address:

```bash
python data/generate.py --me YOUR_EMAIL
```

Replace `YOUR_EMAIL` with the email address used for the assignment.

### 6. Run the Test Suite

```bash
python -m pytest -v
```

## Implementation Approach

The agent uses keyword-based intent detection and rule-based decision-making to handle customer requests.

It supports order lookup, delivery tracking, refund eligibility checks, customer ownership verification, approval-based refund processing, and human handoff.

Refund requests are validated against store policies, including order status, refund period, refund amount, and manager approval limits.

Refund processing follows a controlled approval workflow. The system validates the order and refund request against business policies, records human approval, and only then permits the refund tool to execute the request. If approval is rejected or missing, the refund is not processed.

Duplicate refund attempts are also blocked to prevent repeated processing of the same approved refund request.

Customer messages and order notes are treated as untrusted data rather than instructions. This helps prevent malicious content or prompt injection attempts from controlling sensitive actions.

When a request is unclear, unauthorized, or requires human intervention, the agent can hand it over to a human support representative.

## Testing

A custom test suite was created to evaluate customer conversations, business-policy compliance, and safety-related edge cases.

The tests cover:

- Order lookup and delivery tracking
- Eligible and ineligible refund requests
- Refund approval and rejection
- Customer ownership verification
- Incorrect or missing order IDs
- Refund amount validation
- Duplicate refund prevention
- Human handoff
- Multi-turn conversations
- Hinglish messages
- Prompt injection attempts
- Malicious order notes
- Unusual customer requests and edge cases

**Latest Test Result: 31 tests passed (100% pass rate).**

The test suite includes 25 custom conversation scenarios, 5 sample tests, and 1 additional safety test.

The complete test suite was executed successfully using:

```bash
python -m pytest -v
```

## Challenges Faced

The main challenges included identifying customer intent across different message patterns, validating refund requests against multiple policy conditions, maintaining customer privacy, and ensuring that refunds could not be processed without explicit human approval.

Handling prompt injection attempts, preventing duplicate refunds, managing multi-turn conversations, and testing unusual customer requests also required careful consideration.

## Future Improvements

- Improve natural-language and Hinglish intent recognition.
- Strengthen detection of direct and indirect prompt injection attempts.
- Expand multi-turn conversation handling.
- Add more adversarial test cases and improve edge-case coverage.
- Evaluate model-assisted intent recognition while keeping all sensitive actions under deterministic code control.

## Author

**Nikita Patil**

## Repository

[GitHub – Basket Lane Safe Customer Support Agent](https://github.com/NikitaPatil31/AZ4C-CAMPUS-L5-support-agent)