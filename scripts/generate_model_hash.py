import hashlib
from pathlib import Path

MODEL_PATH = Path("ml/model/model.joblib")
HASH_PATH = Path("ml/model/model.sha256")


def generate_hash() -> str:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    sha256 = hashlib.sha256()

    with MODEL_PATH.open("rb") as model_file:
        for chunk in iter(lambda: model_file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


if __name__ == "__main__":
    model_hash = generate_hash()
    HASH_PATH.write_text(f"{model_hash}  {MODEL_PATH.name}\n", encoding="utf-8")
    print(f"Model SHA256: {model_hash}")
    print(f"Hash saved to: {HASH_PATH}")
