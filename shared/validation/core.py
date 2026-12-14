"""Lightweight dataframe validation shared by all four project pipelines.

Deliberately not a dependency on Great Expectations or pandera: the checks
each pipeline needs (required columns, non-null keys, numeric ranges,
allowed categories) are simple enough that a small helper is easier to
reason about than a heavy framework.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd


@dataclass
class ValidationReport:
    total_rows: int
    valid_rows: int
    errors: list[str] = field(default_factory=list)
    invalid_row_indices: set[int] = field(default_factory=set)

    @property
    def is_valid(self) -> bool:
        return not self.errors and len(self.invalid_row_indices) == 0

    def raise_if_invalid(self, max_invalid_ratio: float = 0.0) -> None:
        if not 0.0 <= max_invalid_ratio <= 1.0:
            raise ValueError("max_invalid_ratio must be between 0.0 and 1.0")

        invalid_ratio = len(self.invalid_row_indices) / self.total_rows if self.total_rows else 0.0
        if self.errors:
            raise ValueError(f"Validation failed: {self.errors}")
        if invalid_ratio > max_invalid_ratio:
            raise ValueError(
                f"Validation failed: {invalid_ratio:.1%} of rows invalid "
                f"(threshold {max_invalid_ratio:.1%}). "
                f"{len(self.invalid_row_indices)}/{self.total_rows} rows quarantined."
            )


def validate_dataframe(
    df: pd.DataFrame,
    *,
    required_columns: list[str],
    not_null_columns: list[str] | None = None,
    numeric_ranges: dict[str, tuple[float, float]] | None = None,
    allowed_values: dict[str, set] | None = None,
) -> ValidationReport:
    """Validate required fields and row-level constraints.

    Missing columns referenced by any validation rule are reported as
    schema errors rather than surfacing as an incidental pandas KeyError.
    Numeric constraints coerce values only for checking; source data is not
    mutated. Non-numeric and null values fail numeric-range validation.
    """
    errors: list[str] = []
    invalid_rows: set[int] = set()

    not_null_columns = not_null_columns or []
    numeric_ranges = numeric_ranges or {}
    allowed_values = allowed_values or {}

    required_missing = [c for c in required_columns if c not in df.columns]
    if required_missing:
        errors.append(f"missing required columns: {required_missing}")

    constrained_columns = set(not_null_columns) | set(numeric_ranges) | set(allowed_values)
    constrained_missing = sorted(constrained_columns - set(df.columns))
    if constrained_missing:
        errors.append(f"missing columns referenced by validation rules: {constrained_missing}")

    if errors:
        return ValidationReport(total_rows=len(df), valid_rows=0, errors=errors)

    for col in not_null_columns:
        invalid_rows |= set(df.index[df[col].isna()])

    for col, (lo, hi) in numeric_ranges.items():
        numeric = pd.to_numeric(df[col], errors="coerce")
        out_of_range = numeric.isna() | (numeric < lo) | (numeric > hi)
        invalid_rows |= set(df.index[out_of_range])

    for col, allowed in allowed_values.items():
        invalid_rows |= set(df.index[~df[col].isin(allowed)])

    return ValidationReport(
        total_rows=len(df),
        valid_rows=len(df) - len(invalid_rows),
        errors=errors,
        invalid_row_indices=invalid_rows,
    )
