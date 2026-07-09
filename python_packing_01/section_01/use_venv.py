import time
from tqdm import trange


total = 20

for i in trange(total):
    print(f"{i + 1}/{total} - Sleeping for 1 second...")
    time.sleep(1)

    print(f"{i + 1}/{total} - Finished sleeping.")