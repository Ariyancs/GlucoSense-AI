from pydantic import BaseModel
from typing import List


class FeatureContribution(BaseModel):
    feature: str
    value: float
    impact: float


class PlotResponse(BaseModel):
    waterfall: str
    bar: str


class ExplainResponse(BaseModel):
    prediction: float
    base_value: float
    feature_contributions: List[FeatureContribution]
    clinical_interpretation: str
    plots: PlotResponse