from app.models.common import Tokens
from typing import Any


class TokenTracker:
    """Tracks token usage and costs across multiple LLM operations"""

    def __init__(self) -> None:
        """Initialize tracker with all metrics set to zero"""
        self.total_cost = 0
        self.total_tokens = 0
        self.output_tokens = 0
        self.input_tokens = 0
        self.reset()

    def reset(self) -> None:
        """Reset all counters to zero"""
        self.input_tokens: int = 0
        self.output_tokens: int = 0
        self.total_tokens: int = 0
        self.total_cost: float = 0.0

    def update(
        self,
        input_tokens: int,
        output_tokens: int,
        total_tokens: int,
        total_cost: float,
    ) -> None:
        """
        Update tracking metrics with new usage data

        Args:
            input_tokens: Prompt tokens used
            output_tokens: Completion tokens generated
            total_tokens: Combined token count
            total_cost: Monetary cost of the operation
        """
        self.input_tokens += input_tokens
        self.output_tokens += output_tokens
        self.total_tokens += total_tokens
        self.total_cost += total_cost

    @property
    def billing_info(self) -> Tokens:
        """
        Returns current billing information as a dict

        Returns:
            Tokens: Billing information
            - input_tokens: Total prompt tokens
            - output_tokens: Total completion tokens
            - total_tokens: Combined total
            - total_cost: Cumulative cost
        """
        return Tokens(
            input_tokens=self.input_tokens,
            output_tokens=self.output_tokens,
            total_tokens=self.total_tokens,
            total_cost=self.total_cost,
        )


class UsageExtractor:
    """
    Provider-agnostic usage extractor.
    Can extract token counts and cost from any LLM response.
    """

    @staticmethod
    def extract(raw: Any) -> Tokens:
        token_usage = getattr(raw, "response_metadata", {}).get("token_usage") or getattr(raw, "usage", None) or {}

        return Tokens(
            input_tokens=token_usage.get("prompt_tokens", 0),
            output_tokens=token_usage.get("completion_tokens", 0),
            total_tokens=token_usage.get("total_tokens", 0),
            total_cost=token_usage.get("cost", 0),
        )
