import logging
import os
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "api_etl.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)

from extract_api import extract_api
from transform_api import transform_users
from load_api import load_users



def run_pipeline():

    pipeline_start = time.perf_counter()

    logging.info("API ETL Pipeline Started...")

    try:
        extract_start = time.perf_counter()

        users = extract_api()

        extract_time = time.perf_counter() - extract_start

        logging.info("Extraction Completed in %.3f in seconds.", extract_time)

        if users is None:
            logging.error("Extraction Failed... Pipeline Stopped...")
            return None

        logging.info(f"Extracted {len(users)} Users.")

        if not users:
            logging.error("NO New User Received From API..")
            return

        transform_start = time.perf_counter()

        transform_result = transform_users(users)

        transform_time = time.perf_counter() - transform_start

        logging.info("Transformation Completed %.3f in Seconds.",transform_time)

        if transform_result is None:
            logging.error("Transformation Failed... Pipeline Stopped...")
            return None

        valid_users,rejected_user = transform_result
        logging.info(f"Valid Users:{len(valid_users)}.")
        logging.info(f"Rejected Users:{len(rejected_user)}.")

        load_start = time.perf_counter()

        load_result = load_users(valid_users)

        load_time = time.perf_counter() - load_start

        logging.info("Loading Completed %.3f in Seconds.",load_time)
        

        if load_result is None:
            logging.error("Loading Failed... Pipeline Stopped...")
            return None
        else:
            inserted_users,updated_users = load_result
            logging.info(f"Successfully Loaded.... Inserted:{inserted_users} | Updated:{updated_users}")


        logging.info("API ETL Pipeline Executed Completed...")
        logging.info("API ETL Pipeline Completed Successfully.")

        return True

    except Exception:
        logging.error("Unexcepted API ETL Pipeline Failure..")

        return None

    finally:
        Pipeline_End = time.perf_counter() - pipeline_start

        logging.info("Total Excution Time: %.3f in Seconds.",Pipeline_End)
    


if __name__ == "__main__":
    run_pipeline()




