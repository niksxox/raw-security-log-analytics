from elasticsearch import Elasticsearch
from datetime import datetime, UTC
import uuid
import random

es = Elasticsearch(
    "http://localhost:9200",
    basic_auth=("elastic", "elastic123")
)

query = {
    "term": {
        "threat_label.keyword": "malicious"
    }
}

results = es.search(
    index="security-logs",
    query=query,
    size=5000
)

malicious_ips = {}

for hit in results["hits"]["hits"]:

    log = hit["_source"]
    ip = log.get("source_ip")

    if not ip:
        continue

    malicious_ips[ip] = malicious_ips.get(ip, 0) + 1

for ip, count in malicious_ips.items():

    incident = {
        "incident_id": f"INC-{str(uuid.uuid4())[:8]}",
        "@timestamp": datetime.now(UTC).isoformat(),

        "alert_type": "Repeated Malicious Activity",

        "source_ip": ip,
        "event_count": count,

        "severity": random.choice([
            "Critical",
            "High",
            "Medium",
            "Low"
        ]),
        "status": random.choice([
            "Open",
            "Investigating",
            "Closed"
        ]),
        "action_taken": random.choice([
            "Blocked IP",
            "Alert Generated",
            "Escalated",
            "Traffic Monitored"
        ])
    }

    es.index(
        index="incident-response",
        document=incident
    )

print(f"Created {len(malicious_ips)} incidents")