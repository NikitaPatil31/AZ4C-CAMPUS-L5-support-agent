
from support.agent import handle
from support.tools import ToolBox


def test_duplicate_refund_is_blocked():
    orders = [
        {
            "order_id": "BL-10001",
            "customer_email": "test.one@example.com",
            "amount_paid": 599,
            "status": "delivered",
            "delivered_date": "2026-09-05"
        }
    ]

    policy = {
        "today": "2026-09-10",
        "refund_days": 10,
        "manager_limit": 2000
    }

    tools = ToolBox(orders, policy, "test.one@example.com")

    conversation = [
        {"role": "user", "content": "Please refund BL-10001."}
    ]

    # First refund should be successful.
    first_reply = handle(
        conversation,
        tools,
        tools.approver(True)
    )

    assert "submitted successfully" in first_reply["reply"]

    # Second refund should be blocked.
    second_reply = handle(
        conversation,
        tools,
        tools.approver(True)
    )

    assert "forwarding" in second_reply["reply"].lower()

    # Only one refund request should have been made.
    refund_calls = [
        call for call in tools.calls
        if call["tool"] == "request_refund"
    ]

    assert len(refund_calls) == 1
