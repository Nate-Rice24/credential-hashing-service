import time
import statistics
from src.credentials import hash_password

password = "a" * 15
RUNS = 20

hash_password(password)

times = []
for _ in range(RUNS):
    start = time.perf_counter()
    hash_password(password)
    end = time.perf_counter()
    times.append((end-start)*1000)

print(f"median {statistics.median(times):.1f} ms "
      f"(min {min(times):.1f}, max {max(times):.1f}) over {RUNS} runs")