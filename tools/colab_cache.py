# Optional private Colab cache helper
#
# This code is NOT part of the professor-facing notebook.
# Run only in your own authenticated Colab runtime AFTER P1.7,
# if you want to save/restore a private metadata checkpoint.
# Keep all raw email archives out of public GitHub.
# The CACHE_RAW_ARCHIVE switch defaults to False.
#
# On restore, metadata alone does not recreate the original email body
# text necessary for text vectorization; re-access a lawful raw source.
#
# P1.8 — Private Drive save/restore (not required for this session's P1.7 output)
# No training. When saving, metadata is text-free; optional raw archive stays PRIVATE.
from pathlib import Path
import json, shutil
import pandas as pd

from google.colab import drive
drive.mount("/content/drive")

CACHE_DIR = Path("/content/drive/MyDrive/DataMining/cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)
metadata_file = CACHE_DIR / "phase1_raw_metadata.jsonl"
cohort_file = CACHE_DIR / "phase1_5class_cohort.jsonl"
manifest_file = CACHE_DIR / "phase1_manifest.json"

if "df" in globals() and "cohort" in globals():
    # SAVE: JSONL avoids unsafe pickle object deserialization.
    df.to_json(metadata_file, orient="records", lines=True, force_ascii=False)
    cohort.to_json(cohort_file, orient="records", lines=True, force_ascii=False)
    manifest_file.write_text(json.dumps(cohort_audit, indent=2), encoding="utf-8")
    print("Saved private parsed metadata and candidate cohort:", CACHE_DIR)

    # Explicitly opt in only after checking real-email source storage terms.
    CACHE_RAW_ARCHIVE = False
    if CACHE_RAW_ARCHIVE and "archive" in globals():
        source_file = Path(archive)
        target_file = CACHE_DIR / ("berkeley_source_archive.zip"
                                  if source_file.suffix.lower() == ".zip"
                                  else "berkeley_source_archive.tar.gz")
        shutil.copy2(source_file, target_file)
        print("Saved private archive:", target_file.name)
else:
    # RESTORE: make df and cohort available after a Colab runtime reset.
    if not (metadata_file.exists() and cohort_file.exists() and manifest_file.exists()):
        raise FileNotFoundError("No Phase 1 private checkpoint yet. Run P1.7 then P1.8 once.")
    df = pd.read_json(metadata_file, lines=True, dtype={"id": "string"})
    cohort = pd.read_json(cohort_file, lines=True, dtype={"id": "string"})
    for frame in (df, cohort):
        frame["genres"] = frame["genres"].apply(lambda x: tuple(int(g) for g in x))
        frame["genre_votes"] = frame["genre_votes"].apply(
            lambda x: {int(k): int(v) for k, v in x.items()}
        )
    cohort_audit = json.loads(manifest_file.read_text(encoding="utf-8"))
    source_info = {
        "source": cohort_audit.get("source"),
        "sha256": cohort_audit.get("archive_sha256"),
    }
    print("Restored metadata and final candidate cohort:", len(df), len(cohort))
print("Cache checkpoint complete — no model trained.")