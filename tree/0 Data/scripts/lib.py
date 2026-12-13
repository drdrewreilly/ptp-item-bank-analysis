from pathlib import Path
import pandas as pd
import json


# Create file paths
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
COMBINED_DIR = OUTPUT_DIR / "combined"

# Combine value and label files into a single file for each study/population

def json_safe(value):
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value


def rows_match(labels: pd.DataFrame, values: pd.DataFrame) -> bool:
    matching_columns = 0
    for column in ("Progress", "Duration (in seconds)", "Age"):
        if column not in labels.columns or column not in values.columns:
            continue

        label_values = pd.to_numeric(labels[column], errors="coerce")
        value_values = pd.to_numeric(values[column], errors="coerce")
        equal_values = label_values.eq(value_values) | (
            label_values.isna() & value_values.isna()
        )
        if equal_values.all():
            matching_columns += 1

    return matching_columns >= 2


def combine(labels: pd.DataFrame, values: pd.DataFrame) -> pd.DataFrame:
    if len(labels) != len(values):
        raise ValueError("Labels and values must have the same number of rows")
    if not rows_match(labels, values):
        raise ValueError("Labels and values rows do not appear to be aligned")

    ptp_columns = []
    for index, column in enumerate(labels.columns):
        normalized = "".join(
            character for character in column.lower() if character.isalnum()
        )
        if normalized.startswith("ptp") and normalized[3:].isdigit():
            item_number = int(normalized[3:])
            if item_number <= 64:
                ptp_columns.append(index)
    if not ptp_columns:
        raise ValueError("No PtP columns numbered 1-64 were found")

    last_ptp_index = max(ptp_columns)
    combined_columns = {
        column: labels[column].copy() for column in labels.columns[:3]
    }
    for column in labels.columns[3 : last_ptp_index + 1]:
        if column not in values.columns:
            combined_columns[column] = labels[column].copy()
            continue

        combined_columns[column] = [
            json.dumps(
                {"label": json_safe(label), "value": json_safe(value)},
                ensure_ascii=False,
                separators=(",", ":"),
            )
            for label, value in zip(labels[column], values[column])
        ]

    for column in labels.columns[last_ptp_index + 1 :]:
        combined_columns[column] = labels[column].copy()

    if "participant_uuid" in values.columns:
        combined_columns["participant_uuid"] = values["participant_uuid"].copy()
    return pd.DataFrame(combined_columns, index=labels.index)