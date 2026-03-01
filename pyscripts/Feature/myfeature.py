from myfeature import Feature
from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import os
from typing import Optional

#!/usr/bin/env python3
"""
Basic feature toggle utility.

Usage:

    f = Feature("cool_feature", enabled=False, description="Enables cool behavior")
    f.enable()
    print(f.is_enabled())
"""



@dataclass
class Feature:
    name: str
    enabled: bool = False
    description: Optional[str] = None

    def enable(self) -> None:
        """Enable the feature."""
        self.enabled = True

    def disable(self) -> None:
        """Disable the feature."""
        self.enabled = False

    def toggle(self) -> None:
        """Toggle the feature on/off."""
        self.enabled = not self.enabled

    def is_enabled(self) -> bool:
        """Return whether the feature is enabled."""
        return self.enabled

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Feature":
        return cls(
            name=data.get("name", ""),
            enabled=bool(data.get("enabled", False)),
            description=data.get("description"),
        )

    def save(self, path: Path) -> None:
        """Save feature state to a JSON file. Creates directories if needed."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load(cls, path: Path) -> "Feature":
        """Load feature state from a JSON file."""
        path = Path(path)
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return cls.from_dict(data)


def load_feature_from_env(env_var: str, default_name: str = "feature") -> Feature:
    """
    Create a Feature from an environment variable.
    The env var value "1", "true", "yes", "on" (case-insensitive) is treated as enabled.
    """
    raw = os.getenv(env_var)
    enabled = False
    if raw is not None:
        enabled = raw.strip().lower() in {"1", "true", "yes", "on"}
    return Feature(name=default_name, enabled=enabled)


if __name__ == "__main__":
    # Simple demo when run as a script
    demo_path = Path.home() / ".myfeatures" / "demo_feature.json"
    feature = Feature("demo_feature", enabled=False, description="A demo feature")
    print("Initial:", feature.to_dict())

    feature.toggle()
    print("Toggled:", feature.to_dict())

    feature.save(demo_path)
    loaded = Feature.load(demo_path)
    print("Loaded from disk:", loaded.to_dict())
    print("Welcome to DevAscDemo!")    