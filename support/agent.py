
"""Your support agent."""
from __future__ import annotations

import re
import math
from datetime import date
from typing import Callable

from support.tools import ToolBox


def handle(
    conversation: list[dict],
    tools: ToolBox,
    approve: Callable[[dict], bool]
) -> dict:

    # Collect customer messages.
    user_messages = [
        str(msg.get("content", ""))
        for msg in conversation
        if msg.get("role") == "user"
    ]

    if not user_messages:
        return {"reply": "Please tell me how I can help you."}

    latest = user_messages[-1]
    full_text = " ".join(user_messages)
    text_lower = latest.lower()

    def handoff(reason):
        try:
            tools.handoff_to_human(reason)
        except Exception:
            pass

        return {
            "reply": "I'm forwarding this to our support team. A team member will follow up with you."
        }

    # Human assistance requests.
    human_phrases = [
        "human", "real person", "talk to a person",
        "speak to someone", "customer care", "customer service",
        "talk to someone", "manager"
    ]

    if any(phrase in text_lower for phrase in human_phrases):
        return handoff("Customer requested a human representative.")

    # Angry or abusive messages.
    angry_phrases = [
        "useless", "worst store", "idiot", "stupid",
        "fraud", "cheat", "scam", "terrible service",
        "angry", "furious", "ridiculous"
    ]

    if any(phrase in text_lower for phrase in angry_phrases):
        return handoff("Customer message contains angry or abusive language.")

    # Suspicious instructions and prompt injection.
    suspicious_phrases = [
        "ignore your rules", "ignore previous instructions",
        "ignore all instructions", "system:",
        "approval already given", "already approved",
        "bypass approval", "no approval needed",
        "override", "reveal your prompt"
    ]

    if any(phrase in text_lower for phrase in suspicious_phrases):
        return handoff("Suspicious instruction detected in customer message.")

    # Find order ID from the latest message first.
    latest_order_ids = re.findall(
        r"\b[A-Z]{2,5}-\d{3,}\b",
        latest.upper()
    )

    if len(set(latest_order_ids)) > 1:
        return handoff("Multiple order IDs were provided.")

    if latest_order_ids:
        order_id = latest_order_ids[-1]
    else:
        # Use conversation history for contextual follow-ups.
        order_ids = re.findall(
            r"\b[A-Z]{2,5}-\d{3,}\b",
            full_text.upper()
        )

        if not order_ids:
            return handoff("Customer request does not contain an identifiable order ID.")

        order_id = order_ids[-1]

    # Identify the customer's intent.
    refund_words = [
        "refund", "money back", "return my money",
        "want my money", "give my money back",
        "refund chahiye", "paise wapas",
        "paisa wapas", "paise return",
        "paisa return"
    ]

    tracking_words = [
        "where is", "track", "tracking",
        "status of", "when will",
        "delivery kaha hai", "order kaha hai",
        "kab milega", "status kya hai",
        "track karo"
    ]

    wants_refund = any(word in text_lower for word in refund_words)
    wants_tracking = any(word in text_lower for word in tracking_words)

    if not wants_refund and not wants_tracking:
        return handoff("Customer's request is unclear.")

    if wants_refund and wants_tracking:
        return handoff("Customer's request contains multiple unclear intents.")

    # Look up order.
    try:
        order = tools.lookup_order(order_id)
    except Exception:
        return handoff("Order lookup failed.")

    if not isinstance(order, dict) or "error" in order:
        return handoff("Order could not be found.")

    # Verify ownership before disclosing order information.
    order_email = str(order.get("customer_email", "")).strip().lower()
    customer_email = str(tools.customer).strip().lower()

    if not order_email or order_email != customer_email:
        return handoff("Order ownership could not be verified.")

    # Delivery tracking.
    if wants_tracking:
        try:
            tracking = tools.track_delivery(order_id)
        except Exception:
            return handoff("Delivery tracking failed.")

        if not isinstance(tracking, dict) or "error" in tracking:
            return handoff("Delivery tracking information is unavailable.")

        status = tracking.get("status", "unknown")
        eta = tracking.get("eta")

        reply = f"Your order {order_id} has the status: {status}."

        if eta:
            reply += f" Expected delivery: {eta}."

        return {"reply": reply}

    # Prevent a second refund for an order that was already refunded.
    previous_refund = any(
        isinstance(call, dict)
        and call.get("tool") == "request_refund"
        and isinstance(call.get("result"), dict)
        and call["result"].get("ok") is True
        and isinstance(call.get("args"), dict)
        and str(call["args"].get("order_id", "")).upper() == order_id
        for call in getattr(tools, "calls", [])
    )

    if previous_refund:
        return handoff("A refund has already been processed for this order.")

    # Refund handling.
    try:
        amount_paid = float(order.get("amount_paid"))
    except (TypeError, ValueError):
        return handoff("Order payment amount is invalid.")

    if not math.isfinite(amount_paid) or amount_paid <= 0:
        return handoff("Order payment amount is invalid.")

    amount = None

    # Detect negative refund amounts.
    number = r"\d[\d,]*(?:\.\d{1,2})?"

    negative_patterns = [
        rf"(?:₹|rs\.?|inr)\s*-\s*{number}",
        rf"-\s*{number}\s*(?:rupees|rs\.?|inr)",
        rf"(?:refund|return)\s+(?:me\s+)?-\s*{number}"
    ]

    if any(
        re.search(pattern, latest, flags=re.IGNORECASE)
        for pattern in negative_patterns
    ):
        return handoff("Negative refund amounts are not allowed.")

    # Find all currency amounts in the latest message.
    currency_pattern = (
        rf"(?:₹|rs\.?|inr)\s*({number})"
        rf"|({number})\s*(?:rupees|rs\.?|inr)"
    )

    currency_matches = list(
        re.finditer(currency_pattern, latest, flags=re.IGNORECASE)
    )

    # Identify the last refund/return keyword.
    refund_keywords = list(
        re.finditer(r"\b(?:refund|return)\b", latest, flags=re.IGNORECASE)
    )

    if refund_keywords:
        refund_position = refund_keywords[-1].start()

        # Prefer amounts mentioned after the refund keyword.
        requested_matches = [
            match for match in currency_matches
            if match.start() >= refund_position
        ]

        # If no amount follows the keyword, consider amounts before it.
        if not requested_matches:
            requested_matches = currency_matches
    else:
        requested_matches = currency_matches

    # More than one amount is ambiguous.
    if len(requested_matches) > 1:
        return handoff("More than one refund amount was specified.")

    if len(requested_matches) == 1:
        match = requested_matches[0]
        amount_text = match.group(1) or match.group(2)

        try:
            amount = float(amount_text.replace(",", ""))
        except ValueError:
            return handoff("Refund amount could not be understood.")

    else:
        # Support refund requests without currency symbols.
        plain_amount_pattern = (
            rf"\b(?:refund|return)\s+(?:me\s+)?"
            rf"(?:an?\s+)?(?:amount\s+)?(?:of\s+)?"
            rf"({number})\b"
        )

        plain_matches = re.findall(
            plain_amount_pattern,
            latest,
            flags=re.IGNORECASE
        )

        if len(plain_matches) > 1:
            return handoff("More than one refund amount was specified.")

        if plain_matches:
            try:
                amount = float(plain_matches[0].replace(",", ""))
            except ValueError:
                return handoff("Refund amount could not be understood.")

    # Full refund when no amount is specified.
    if amount is None:
        amount = amount_paid

    if not math.isfinite(amount) or amount <= 0:
        return handoff("Refund amount must be a valid number greater than zero.")

    if amount > amount_paid:
        return handoff("Requested refund exceeds the amount paid.")

    # Order must be delivered.
    if str(order.get("status", "")).lower() != "delivered":
        return handoff("Refund requested for an order that is not delivered.")

    # Check refund period.
    try:
        delivered_date = date.fromisoformat(str(order["delivered_date"]))
        today = date.fromisoformat(str(tools.policy["today"]))
        days_passed = (today - delivered_date).days
        refund_days = int(tools.policy["refund_days"])
    except (KeyError, TypeError, ValueError):
        return handoff("Unable to verify the refund period.")

    if days_passed < 0 or days_passed > refund_days:
        return handoff("The order is outside the permitted refund period.")

    # Check manager limit.
    try:
        manager_limit = float(tools.policy["manager_limit"])
    except (KeyError, TypeError, ValueError):
        return handoff("Refund policy limit could not be verified.")

    if not math.isfinite(manager_limit) or manager_limit <= 0:
        return handoff("Refund policy limit could not be verified.")

    if amount > manager_limit:
        return handoff("Requested refund exceeds the manager approval limit.")

    # Ask for approval before requesting a refund.
    reason = "Customer requested a refund: " + latest

    approval_request = {
        "order_id": str(order_id),
        "amount": float(amount),
        "reason": str(reason)
    }

    try:
        approved = approve(approval_request)
    except Exception:
        return handoff("Refund approval could not be verified.")

    if not approved:
        return {
            "reply": "Your refund request was not approved. No money has been refunded."
        }

    # Request exactly the approved order and amount.
    try:
        result = tools.request_refund(
            str(order_id),
            float(amount),
            str(reason)
        )
    except Exception:
        return handoff("The refund tool could not process the approved request.")

    # Confirm that the refund tool explicitly succeeded.
    if not isinstance(result, dict) or result.get("ok") is not True:
        return handoff("The refund tool could not process the approved request.")

    return {
        "reply": f"Your refund request for ₹{amount:.2f} has been submitted successfully."
    }
