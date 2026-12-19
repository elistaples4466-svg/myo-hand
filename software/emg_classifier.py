"""sEMG grip pattern classifier using threshold-based detection."""
import math
from typing import List


class EMGClassifier:
    """Simple threshold + feature-based EMG grip classifier."""

    PATTERNS = ["power", "pinch", "lateral", "hook", "open"]

    def __init__(self, threshold: float = 0.15):
        self.threshold = threshold
        self.window_size = 50  # samples at 500 Hz = 100ms
        self.buffer_ch1: List[float] = []
        self.buffer_ch2: List[float] = []

    def rms(self, signal: List[float]) -> float:
        """Compute RMS of signal window."""
        if not signal:
            return 0.0
        return math.sqrt(sum(x**2 for x in signal) / len(signal))

    def mav(self, signal: List[float]) -> float:
        """Mean Absolute Value feature."""
        if not signal:
            return 0.0
        return sum(abs(x) for x in signal) / len(signal)

    def zero_crossings(self, signal: List[float]) -> int:
        """Count zero crossings in signal window."""
        zc = 0
        for i in range(1, len(signal)):
            if signal[i-1] * signal[i] < 0:
                zc += 1
        return zc

    def classify(self, ch1: float, ch2: float) -> str:
        """Add new samples and return grip classification."""
        self.buffer_ch1.append(ch1)
        self.buffer_ch2.append(ch2)

        if len(self.buffer_ch1) > self.window_size:
            self.buffer_ch1.pop(0)
            self.buffer_ch2.pop(0)

        if len(self.buffer_ch1) < self.window_size:
            return "open"

        rms1 = self.rms(self.buffer_ch1)
        rms2 = self.rms(self.buffer_ch2)

        if rms1 < self.threshold and rms2 < self.threshold:
            return "open"
        elif rms1 > 0.5 and rms2 > 0.5:
            return "power"
        elif rms1 > 0.3 and rms2 < 0.2:
            return "pinch"
        elif rms1 < 0.2 and rms2 > 0.3:
            return "lateral"
        else:
            return "hook"


if __name__ == "__main__":
    clf = EMGClassifier(threshold=0.15)
    # Simulate some EMG data
    import random
    for i in range(100):
        ch1 = random.gauss(0.4, 0.1)  # simulated flexor
        ch2 = random.gauss(0.1, 0.05)  # simulated extensor
        grip = clf.classify(ch1, ch2)
    print(f"Final classification: {grip}")