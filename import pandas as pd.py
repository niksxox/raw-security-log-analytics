import pandas as pd

input_file = "cybersecurity_threat_detection_logs.csv"
output_file = "cybersecurity_threat_detection_logs_1M.csv"

chunks = []
rows_needed = 1000000
rows_collected = 0

for chunk in pd.read_csv(input_file, chunksize=100000):

    chunks.append(chunk)

    rows_collected += len(chunk)

    print(f"Collected {rows_collected}")

    if rows_collected >= rows_needed:
        break

df = pd.concat(chunks)

df = df.head(1000000)

df.to_csv(output_file, index=False)

print("Saved", len(df), "rows")