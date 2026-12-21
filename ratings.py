"""
Rating logic for restaurants (the "service" layer).

Rules:
  - a rating is 1 to 5 stars
  - one rating per customer per restaurant (the database enforces this)
  - a restaurant's score is the average of its ratings, rounded to 1 decimal
"""

from typing import Optional


def is_valid_stars(stars: int) -> bool:
    # TODO (service step): True only for whole numbers from 1 to 5
    raise NotImplementedError


def average(stars: list[int]) -> Optional[float]:
    # TODO (service step): average rounded to 1 decimal, or None if there are no ratings
    raise NotImplementedError
