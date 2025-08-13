from __future__ import annotations
import re
import pandas as pd

BASIC_CLEAN_RE = re.compile(r"\s+")


def basic_clean(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = text.strip()
    text = BASIC_CLEAN_RE.sub(" ", text)
    return text


def apply_basic_clean(df: pd.DataFrame, text_col: str = "text") -> pd.DataFrame:
    out = df.copy()
    if text_col in out.columns:
        out[text_col] = out[text_col].map(basic_clean)
    return out
