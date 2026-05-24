import math
import random
import os
from concurrent.futures import ThreadPoolExecutor


def main():
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(lambda: os.system("fastapi dev ./api/fastapi_main.py"))
        executor.submit(lambda: os.system("cd /frontend"))
        executor.submit(lambda: os.system(" npm run dev"))

if __name__ == "__main__":
    main()