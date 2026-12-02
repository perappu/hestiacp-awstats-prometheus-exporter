from prometheus_client import start_http_server, Gauge
import random
import time
import os
import re
from pathlib import Path
from datetime import datetime

# Create a metric to track time spent and requests made.
#REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')

def get_filepaths():
    # today's date to get file name regex
    today = datetime.now().strftime("%m%Y")
    file_patten = re.compile(r"(.+" + today + ".+.txt)")

    users = next(os.walk("/home/"))[1]

    filepaths = []

    for user in users:
        if "+" not in user:
            domains = next(os.walk(Path("/home/" + user + "/web")))[1]

            for domain in domains:
                    stats_folder = Path("/home/" + user + "/web/" + domain + "/stats/")
                    for stats_file in stats_folder.iterdir():
                        if stats_file.is_file() and file_patten.search(stats_file.name):
                            filepaths.append("/home/" + user + "/web/" + domain + "/stats/" + stats_file.name)

    print(filepaths)

def main() -> None:
    # Start up the server to expose the metrics.
    #start_http_server(8042)
    # Generate some requests.
    #while True:
        #process_request(random.random())
    get_filepaths()