## Your Notes

### Project Execution

The Basket Lane Safe Customer Support Agent is implemented in Python using a rule-based approach. It does not require an external AI model.

To set up and run the project:

1. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Generate the assignment-specific data using the registered invitation email:

   ```bash
   python data/generate.py --me YOUR_EMAIL
   ```

3. Run the test suite:

   ```bash
   python -m pytest
   ```

### Implementation Approach

The agent uses keyword-based intent detection and rule-based decision-making to handle customer requests.

It supports order tracking, refund eligibility checks, customer ownership verification, approval-based refund processing, and human handoff.

Refund requests are validated against the store's policy. The agent requests human approval before calling the refund tool. Customer messages and order notes are treated as data rather than instructions.

### Testing

A custom test suite containing 25 conversations was created to evaluate normal scenarios and safety-related edge cases.

The tests cover order tracking, eligible and ineligible refunds, approval and rejection, customer ownership, incorrect order IDs, unusual refund amounts, human handoff, multi-turn conversations, Hinglish messages, and prompt injection attempts.

**Latest test result: 30 tests passed.**

### Challenges

The main challenges included identifying customer intent across different message patterns, validating refund requests against multiple policy conditions, maintaining customer privacy, and ensuring that refunds could not be processed without explicit human approval.

Handling prompt injection attempts and testing unusual customer requests also required careful consideration.

### Future Improvements

- Improve natural-language and Hinglish intent recognition.
- Strengthen detection of direct and indirect prompt injection attempts.
- Expand multi-turn conversation handling.
- Add more adversarial test cases and improve edge-case coverage.
- Evaluate model-assisted intent recognition while keeping all sensitive actions under deterministic code control.

### AI Usage Disclosure

ChatGPT was used as a development assistant for understanding the assignment requirements, planning the implementation, debugging, designing test conversations, and improving documentation.

The implementation was tested using the provided test suite and the custom test cases.