"""Back-of-the-envelope capacity and unit-cost estimates. Every input is an assumption."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Load:
    """Assumed workload, caching, latency, and token-pricing parameters."""

    users: int = 10_000
    daily_active_share: float = 0.20
    questions_per_active_user: float = 5
    peak_hour_share: float = 0.15
    burst_factor: float = 5
    input_tokens: int = 3_000
    output_tokens: int = 500
    model_seconds: float = 2.0
    cache_hit_share: float = 0.0
    price_input_per_million: float = 0.30
    price_output_per_million: float = 2.50


def estimate(load: Load) -> dict[str, float]:
    """Compute traffic rates, in-flight model calls, token volume, and model spend."""
    # Daily questions = total users x active share x questions per active user.
    questions = load.users * load.daily_active_share * load.questions_per_active_user
    # Average RPS spreads daily volume across 86,400 seconds; peak RPS concentrates
    # peak_hour_share of daily questions into one 3,600-second hour.
    average_per_second = questions / 86_400
    peak = questions * load.peak_hour_share / 3600
    # Burst RPS scales peak-hour arrival rate by burst_factor for short spikes.
    burst = peak * load.burst_factor
    # Only cache misses call the model: billable calls = questions x (1 - cache_hit_share).
    miss_share = 1 - load.cache_hit_share
    calls = questions * miss_share
    # Daily token volume = model calls x tokens per call (input and output separately).
    input_tokens = calls * load.input_tokens
    output_tokens = calls * load.output_tokens
    # Daily cost = (input tokens x input $/1M + output tokens x output $/1M) / 1,000,000.
    cost_day = (
        input_tokens * load.price_input_per_million
        + output_tokens * load.price_output_per_million
    ) / 1_000_000
    return {
        "questions_per_day": questions,
        "average_per_second": average_per_second,
        "peak_per_second": peak,
        "burst_per_second": burst,
        # Little's law: L = lambda x W (in-flight calls = burst miss rate x model_seconds).
        "model_calls_in_flight": burst * miss_share * load.model_seconds,
        "input_tokens_per_day": input_tokens,
        "output_tokens_per_day": output_tokens,
        "model_cost_per_day": cost_day,
        # Monthly model spend assumes a 30-day billing month.
        "model_cost_per_month": cost_day * 30,
    }


def price_per_user(
    model_month: float, fixed_month: float, users: int, gross_margin: float
) -> dict[str, float]:
    """Compute monthly cost per user and target price for the desired gross margin."""
    if users <= 0 or not 0 <= gross_margin < 1:
        raise ValueError("users must be positive and margin between 0 and 1")
    # Unit cost = (monthly model spend + monthly fixed infrastructure cost) / users.
    cost = (model_month + fixed_month) / users
    # Selling price = unit cost / (1 - gross_margin), leaving gross_margin of revenue.
    return {"cost_per_user": cost, "price_per_user": cost / (1 - gross_margin)}
