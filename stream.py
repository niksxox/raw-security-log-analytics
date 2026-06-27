from elasticsearch import Elasticsearch
import pandas as pd
import time
from datetime import datetime, UTC

es = Elasticsearch(
    "http://localhost:9200",
    basic_auth=("elastic","YOUR_PASSWORD")
)

df = pd.read_csv("network_logs_100k.csv")

for _, row in df.iterrows():

    doc = row.to_dict()

    doc["@timestamp"] = datetime.now(UTC).isoformat()

    es.index(
        index="security-logs-live",
        document=doc
    )

    print("Inserted:", row.get("source_ip"))

    time.sleep(1)