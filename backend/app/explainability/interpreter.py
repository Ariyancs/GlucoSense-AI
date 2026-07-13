from typing import List, Dict


def generate_clinical_interpretation(
    prediction: float,
    base_value: float,
    contributions: List[Dict]
):

    positive = [
        c for c in contributions
        if c["impact"] > 0
    ]

    negative = [
        c for c in contributions
        if c["impact"] < 0
    ]

    positive = positive[:3]
    negative = negative[:2]

    summary = []

    summary.append(
        f"The predicted blood glucose level is "
        f"{prediction:.2f} mg/dL."
    )

    if prediction > base_value:

        summary.append(
            "The prediction is above the model's baseline expectation."
        )

    else:

        summary.append(
            "The prediction is below the model's baseline expectation."
        )

    if positive:

        features = ", ".join(
            item["feature"] for item in positive
        )

        summary.append(
            f"The strongest factors increasing the prediction are {features}."
        )

    if negative:

        features = ", ".join(
            item["feature"] for item in negative
        )

        summary.append(
            f"The strongest factors decreasing the prediction are {features}."
        )

    return " ".join(summary)