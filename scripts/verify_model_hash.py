import hashlib
from pathlib import Path

MODEL_PATH = Path("ml/model/model.joblib")
HASH_PATH = Path("ml/model/model.sha256")


def calculate_hash() -> str:
    sha256 = hashlib.sha256()

    with MODEL_PATH.open("rb") as model_file:
        for chunk in iter(lambda: model_file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def verify_hash() -> bool:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    if not HASH_PATH.exists():
        raise FileNotFoundError(f"Hash file not found: {HASH_PATH}")

    expected_hash = HASH_PATH.read_text(encoding="utf-8").split()[0]
    actual_hash = calculate_hash()

    print(f"Expected SHA256: {expected_hash}")
    print(f"Actual SHA256:   {actual_hash}")

    if expected_hash != actual_hash:
        print("ERROR: Model integrity verification FAILED.")
        return False

    print("SUCCESS: Model integrity verification PASSED.")
    return True


if __name__ == "__main__":
    raise SystemExit(0 if verify_hash() else 1)
