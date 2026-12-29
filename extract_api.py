import requests 
import logging
import time

def extract_api():
    api_url = "https://jsonplaceholder.typicode.com/users"

    try:
        request_start = time.perf_counter()

        response = requests.get(api_url,timeout=30)

        request_time = time.perf_counter() - request_start

        logging.info("Requesting Completed %.3f in Seconds.",request_time)

        response.raise_for_status()

        customers = response.json()

        logging.info(f"Response status code:{response.status_code}")

        

        if isinstance(customers,list):
            logging.info(f"Converted data Type:{type(customers)}")
            logging.info(f"Extracted Customers {len(customers)} Record.") 
            return customers
        else:
            logging.info("customers data Is Not A List()")
            return None
        
        
    except requests.exceptions.RequestException as error:
        logging.error(f"API Extraction Failed:{error}")
        return None

def extract_api_paginated():

    api_url = "https://jsonplaceholder.typicode.com/users"

    page = 1
    page_size = 3

    all_customers = []

    try:
        while True:
            response = requests.get(api_url,params={"_page" : 1 , "_limit" : 3} , timeout= 30)

            response.status_code

            customers = response.json()

            if isinstance(customers,list):
                logging.info("API Response Is a List.")
            else:
                logging.info("API Response Is Not List.")

            if not customers:
                logging.info("No more API record Available.")
                break

            all_customers.extend(customers)

            logging.info(f"page:{page} Extracted {len(customers)} records.")

            page += 1

            logging.info(f"Total API Response Record:{len(all_customers)}.")

            return all_customers
    except requests.exceptions.RequestException as request_error:
        logging.info(f"API Response Extraction Failed:{request_error}")
        return None
    except ValueError as value_error:
        logging.info(f"Invalid JSON Data: {value_error}")
        return None
    

