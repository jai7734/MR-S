import logging
from pathlib import Path
from .loader import iter_image_batches, run_mock_batch_inference


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    sample_dir = Path("sample_images")
    sample_dir.mkdir(exist_ok=True)
    for name in ["img_1.jpg", "img_2.png", "img_3.jpeg", "notes.txt"]:
        (sample_dir / name).touch()

    for batch_num, batch in enumerate(iter_image_batches(sample_dir, batch_size=2), start=1):
        logging.info("Loaded batch %d with %d images", batch_num, len(batch))
        predictions = run_mock_batch_inference(batch)
        for pred in predictions:
            print(pred.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
