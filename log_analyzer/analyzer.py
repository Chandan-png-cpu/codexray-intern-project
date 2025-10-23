\
            # log_analyzer/analyzer.py
            import re
            from collections import Counter
            import sys

            def analyze_log(file_path):
                levels = Counter()
                errors = Counter()
                error_msg_re = re.compile(r'ERROR[:\s-]*(.*)', re.IGNORECASE)

                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    for line in f:
                        line = line.strip()
                        if not line:
                            continue
                        if "INFO" in line:
                            levels["INFO"] += 1
                        elif "WARN" in line or "WARNING" in line:
                            levels["WARN"] += 1
                        elif "ERROR" in line:
                            levels["ERROR"] += 1
                            m = error_msg_re.search(line)
                            msg = m.group(1).strip() if m else line
                            errors[msg] += 1

                return {
                    "level_counts": dict(levels),
                    "top_5_errors": errors.most_common(5)
                }

            if __name__ == "__main__":
                if len(sys.argv) < 2:
                    print("Usage: python analyzer.py <logfile>")
                    sys.exit(1)
                path = sys.argv[1]
                res = analyze_log(path)
                print("Log level counts:", res["level_counts"])
                print("Top 5 errors:")
                for msg, cnt in res["top_5_errors"]:
                    print(f"{cnt}x - {msg}")
