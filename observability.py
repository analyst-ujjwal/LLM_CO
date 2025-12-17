import time
import logging

logging.basicConfig(level=logging.INFO)

def trace(stage):
    logging.info(f"[TRACE] {stage}")

class Timer:
    def __enter__(self):
        self.start = time.time()
    def __exit__(self, *_):
        logging.info(f"[TIME] {time.time() - self.start:.2f}s")
