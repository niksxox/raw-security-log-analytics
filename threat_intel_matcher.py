from elasticsearch import Elasticsearch
from datetime import datetime, UTC
import uuid

es = Elasticsearch(
    "http://localhost:9200",
    basic_auth=("elastic","elastic123")
)

ioc_results = es.search(
    index="threat-intel",
    size=1000,
    query={"match_all": {}}
)

ioc_ips = {
    hit["_source"]["ioc_ip"]
    for hit in ioc_results["hits"]["hits"]
}

logs = es.search(
    index="security-logs-v2",
    size=5000,
    query={"match_all": {}}
)

matches = 0

for hit in logs["hits"]["hits"]:

    log = hit["_source"]

    ip = log.get("source_ip")

    if ip in ioc_ips:

        incident = {
            "incident_id": f"IOC-{str(uuid.uuid4())[:8]}",
            "@timestamp": datetime.now(UTC).isoformat(),

            "severity": "Critical",
            "alert_type": "Threat Intelligence Match",

            "source_ip": ip,

            "status": "Open",
            "action_taken": "Blocked IP"
        }

        es.index(
            index="incident-response",
            document=incident
        )

        matches += 1

print(f"Created {matches} IOC incidents")