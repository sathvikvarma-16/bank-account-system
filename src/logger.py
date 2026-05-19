import logging 
import os
os.makedirs('logs', exist_ok=True)   # simple understanding : creates log folder
logging.basicConfig(filename='logs/banking_system.log', level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s') 
# creates bank.log 
#records the time of log, level of log and message of log

def get_logger():
    return logging
