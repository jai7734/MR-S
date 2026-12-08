import logging
from collections.abc import Iterator
from pathlib import Path

from shared_schemas import (
    ConditionDetection,
    CropAnalysisResult,
    CropHealthStatus,
    SeverityLevel,
)
from .timing import timer

logger = logging.getLogger(__name__)

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def iter_image_batches(
    directory: Path,
    batch_size: int = 4,
    recursive: bool = True,
) -> Iterator[list[Path]]:
    """Yield batches of valid image file paths from a directory."""
    if not directory.exists() or not directory.is_dir():
        raise FileNotFoundError(f"Image directory not found: {directory}")

    paths = directory.rglob("*") if recursive else directory.iterdir()
    batch: list[Path] = []

    for path in sorted(paths):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            batch.append(path)
            if len(batch) == batch_size:
                yield batch
                batch = []

    if batch:
        yield batch


@timer
def run_mock_batch_inference(batch: list[Path], crop_type: str = "Tomato") -> list[CropAnalysisResult]:
    """Simulate vision inference over a batch of image paths and return validated schemas."""
    results: list[CropAnalysisResult] = []
    for idx, image_path in enumerate(batch):
        logger.debug("Processing image: %s", image_path.name)
        if idx % 2 == 0:
            result = CropAnalysisResult(
                image_id=image_path.name,
                crop_type=crop_type,
                status=CropHealthStatus.HEALTHY,
            )
        else:
            result = CropAnalysisResult(
                image_id=image_path.name,
                crop_type=crop_type,
                status=CropHealthStatus.DISEASED,
                detections=[
                    ConditionDetection(
                        condition_name="Leaf Spot",
                        confidence=0.88,
                        severity=SeverityLevel.LOW,
                    )
                ],
                recommended_actions=["Monitor leaf spread", "Avoid overhead watering"],
            )
        results.append(result)
    return results
