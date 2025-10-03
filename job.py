import time
import sys

print("Cloud Run Job started!")
for i in range(5):
    print(f"Working... step {i+1}/5")
    time.sleep(1)

print("Job completed successfully!")
sys.exit(0)
