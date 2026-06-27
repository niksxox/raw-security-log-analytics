import os
import time
import sys
import json
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk, BulkIndexError
import pandas as pd

WATCH_DIR = "/app/excel_files"
CHUNK_SIZE = 500
PROCESSED_FILES = set()


def clean_key(k):
    return (
        str(k).strip().lower()
        .replace(" ", "_")
        .replace(".", "_")
        .replace("-", "_")
        .replace("@", "")
        .replace("/", "_")
        .replace("\\", "_")
    )


def clean_value(v):
    if pd.isna(v):
        return None

    if isinstance(v, str):
        stripped = v.strip()

        if stripped.lower() in (
            "-", "", "n/a",
            "null", "none", "unknown"
        ):
            return None

        return stripped

    if isinstance(v, float) and v.is_integer():
        return int(v)

    if hasattr(v, "isoformat"):
        return v.isoformat()

    if hasattr(v, "item"):
        return v.item()

    return v


def connect_es(retries=20, delay=10):
    for i in range(retries):
        try:
            es = Elasticsearch(
                "http://elasticsearch:9200",
                basic_auth=(
                    os.environ.get("ELASTICSEARCH_USERNAME"),
                    os.environ.get("ELASTICSEARCH_PASSWORD")
                ),
                request_timeout=120
            )

            health = es.cluster.health(
                wait_for_status="yellow",
                timeout="10s"
            )

            print(
                f"Connected! Status: {health['status']}",
                flush=True
            )

            return es

        except Exception as e:
            print(
                f"Retry {i+1}/{retries}: {e}",
                flush=True
            )
            time.sleep(delay)

    sys.exit(1)


def ingest_file(es, filepath):
    try:
        print(f"\nReading {filepath}...", flush=True)

        total_rows = 0
        success_total = 0
        chunk_no = 0

        start = time.time()

        for chunk in pd.read_csv(
            filepath,
            chunksize=CHUNK_SIZE,
            low_memory=False
        ):

            chunk_no += 1

            chunk.columns = [
                clean_key(c)
                for c in chunk.columns
            ]

            total_rows += len(chunk)

            records = chunk.to_dict(
                orient="records"
            )

            actions = [
                {
                    "_index": "security-logs",
                    "_source": {
                        k: clean_value(v)
                        for k, v in row.items()
                    }
                }
                for row in records
            ]

            try:
                success, failed = bulk(
                    es,
                    actions,
                    raise_on_error=False
                )

                success_total += success

                print(
                    f"Chunk {chunk_no} | "
                    f"Rows: {total_rows} | "
                    f"Success: {success_total}",
                    flush=True
                )

                if failed:
                    print(
                        f"Sample failure:\n"
                        f"{json.dumps(failed[0], indent=2)}",
                        flush=True
                    )

            except BulkIndexError as e:
                print(
                    f"BulkIndexError: "
                    f"{e.errors[0]}",
                    flush=True
                )

        elapsed = time.time() - start

        print(
            f"\nDone! "
            f"{success_total}/{total_rows} "
            f"indexed in "
            f"{elapsed:.2f}s",
            flush=True
        )

        if success_total > total_rows * 0.5:
            os.remove(filepath)
            print(
                "File removed.",
                flush=True
            )
            PROCESSED_FILES.add(filepath)
        else:
            print(
                "File kept — too many failures.",
                flush=True
            )

    except Exception as e:
        print(
            f"Error: {e}",
            flush=True
        )


def watch(es):
    print(
        f"Watching {WATCH_DIR}...",
        flush=True
    )

    while True:
        try:
            for f in os.listdir(
                WATCH_DIR
            ):

                filepath = os.path.join(
                    WATCH_DIR,
                    f
                )

                if (
                    f.endswith(".csv")
                    and filepath
                    not in PROCESSED_FILES
                ):
                    ingest_file(
                        es,
                        filepath
                    )

        except Exception as e:
            print(
                f"Watch error: {e}",
                flush=True
            )

        time.sleep(5)


if __name__ == "__main__":
    es = connect_es()
    watch(es)