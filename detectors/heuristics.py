import re
import statistics
from detectors.base import BaseDetector, DetectionResult


class StylometryDetector(BaseDetector):
    name = "Local Stylometry Analyzer"

    async def analyze(self, text: str) -> DetectionResult:
        words = re.findall(r"\b\w+\b", text.lower())
        sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]

        if len(words) < 15 or len(sentences) < 2:
            return DetectionResult(
                detector_name=self.name,
                ai_probability=0.0,
                confidence="low",
                details="Text too short for reliable stylometric analysis."
            )

        # Type-Token Ratio (lexical diversity)
        unique_words = set(words)
        ttr = len(unique_words) / len(words)

        # Sentence length variance (burstiness)
        sentence_lengths = [len(re.findall(r"\b\w+\b", s)) for s in sentences]
        std_dev = statistics.stdev(sentence_lengths) if len(sentence_lengths) > 1 else 0.0

        # Lower burstiness + repetitive vocabulary tends to score higher
        burstiness_score = max(0.0, min(100.0, (10.0 - std_dev) * 8.0))
        lexical_score = max(0.0, min(100.0, (0.75 - ttr) * 140.0))

        ai_prob = round((burstiness_score * 0.6) + (lexical_score * 0.4), 2)

        return DetectionResult(
            detector_name=self.name,
            ai_probability=ai_prob,
            confidence="medium",
            details=f"Sentence std_dev={std_dev:.2f}, lexical_diversity={ttr:.2f}"
        )
