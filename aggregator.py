import asyncio
from typing import List
from detectors.base import BaseDetector, DetectionResult


class DetectorAggregator:
    def __init__(self, detectors: List[BaseDetector]):
        self.detectors = detectors

    async def run_all(self, text: str) -> dict:
        tasks = [detector.analyze(text) for detector in self.detectors]
        results: List[DetectionResult] = await asyncio.gather(*tasks)

        valid_scores = [r.ai_probability for r in results if r.confidence != "low"]
        average_score = round(sum(valid_scores) / len(valid_scores), 2) if valid_scores else 0.0

        if average_score >= 70.0:
            verdict = "Likely AI-Generated"
        elif average_score >= 40.0:
            verdict = "Mixed / Uncertain"
        else:
            verdict = "Likely Human-Written"

        return {
            "average_ai_probability": average_score,
            "verdict": verdict,
            "results": results
        }
