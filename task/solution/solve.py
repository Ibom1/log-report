import json
import re
import collections

LOG_PATH = "/app/access.log"
OUT_PATH = "/app/report.json"

def main():
    total = 0
    ips = set()
    path_counts = collections.Counter()

    with open(LOG_PATH) as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            total += 1
            ip, _, _rest = line.partition(" ")
            ips.add(ip)
            m = re.search(r'"([^"]*)"', line)
            if m:
                parts = m.group(1).split(" ")
                if len(parts) >= 2:
                    path_counts[parts[1]] += 1

    top_path = path_counts.most_common(1)[0][0] if path_counts else None

    report = {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }

    with open(OUT_PATH, "w") as out:
        json.dump(report, out)

if __name__ == "__main__":
    main()
