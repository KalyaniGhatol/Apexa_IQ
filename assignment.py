#python task was given 

#Resilient Data Aggregation Service Remote services return partial user statistics. Responses may timeout, contain inconsistent schema, or include duplicate users. Design a concurrent aggregation system producing a reliable dataset. Expected Output: Aggregation Report Users Aggregated : 50 Average Score : 76.4 Failed Sources : 3 Duplicates Merged: 7
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

services_data = [
    [{"id": 1, "score": 80}, {"id": 2, "score": 70}, {"id": 3, "score": 60}],
    [{"id": 2, "score": 100}, {"id": 4, "score": 90}],
    [{"id": 5, "score": 88}, {"id": 6, "score": 92}],
    [{"id": 3, "score": 60}, {"id": 7, "score": 77}],
    [{"id": 8, "score": 66}, {"id": 9, "score": 73}],
]



def fetch_data(service):
    time.sleep(random.uniform(0.5, 2))  


    if random.random() < 0.2:
        raise Exception("Service Timeout")

    return service




def aggregate_services():
    users = {}
    failed_sources = 0
    duplicates = 0

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(fetch_data, service) for service in services_data]

        for future in as_completed(futures):
            try:
                result = future.result()

                for user in result:
                    uid = user["id"]
                    score = user["score"]

                    if uid in users:
                        duplicates += 1
                        users[uid] = (users[uid] + score) / 2
                    else:
                        users[uid] = score

            except Exception:
                failed_sources += 1

    total_users = len(users)
    avg_score = sum(users.values()) / total_users if total_users else 0

    print("Aggregation Report")
    print("Users Aggregated:", total_users)
    print("Average Score:", round(avg_score, 2))
    print("Failed Sources:", failed_sources)
    print("Duplicates Merged:", duplicates)




aggregate_services()