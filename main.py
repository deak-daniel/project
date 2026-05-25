import math
import random
import os
from concurrent.futures import ThreadPoolExecutor


def main():
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(lambda: os.system("fastapi dev ./api/fastapi_main.py"))

if __name__ == "__main__":
    main()