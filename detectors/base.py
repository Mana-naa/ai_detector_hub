from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class DetectionResult:
    detector_name: str
    ai_probability: float  # Value from 0.0 to 100.0
    confidence: str        # "low", "medium", "high"
    details: str


class BaseDetector(ABC):
    name: str = "BaseDetector"

    @abstractmethod
    async def analyze(self, text: str) -> DetectionResult:
        """Analyze input text and return a standardized DetectionResult."""
        pass
