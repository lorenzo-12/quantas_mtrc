import json
import matplotlib.pyplot as plt
import pathlib

X = {}  
n = 100
results_path = pathlib.Path(__file__).parent.parent / "Quantas" / f"results_{n}"
eval_path = pathlib.Path(__file__).parent.parent / "results_evaluation"

def get_info(file_name):
    alg = ""
    if file_name.startswith("dolev"):
        alg = "dolev"
    elif file_name.startswith("cpa"):
        alg = "cpa"
    
    top_type = ""
    if "erdos_renyi" in file_name:
        top_type = "erdos_renyi"
    elif "random_regular" in file_name:
        top_type = "random_regular"
    elif "edge_remover" in file_name:
        top_type = "edge_remover"
        
    net_type = ""
    if "both_network" in file_name:
       net_type = "both"
    if "dolev_network" in file_name:
       net_type = "dolev"
    
    net_name = ""
    for i in range(10):
        if f"network{i}" in file_name:
            net_name = f"network{i}"
    
    
    
    # {n}_{k}_{t}_{ts}_{tl}
    n, k, t, ts, tl = 0, 0, 0, 0, 0
    tmp = file_name.replace(f"{alg}_{top_type}_", "").replace(f"_{net_type}_{net_name}", "")
    tmp = tmp.split("_")
    n = int(tmp[0])
    k = int(tmp[1])
    t = int(tmp[2])
    ts = int(tmp[3])
    tl = int(tmp[4])
    
    return alg, top_type, net_type, net_name, n, k, t, ts, tl


def get_results(file, t):
    
    with open(file, "r", encoding="utf-8") as f:
        if f.read() == "":
            print(f"Warning: {file.name} is empty. Returning default values.")
            return {
                    "avgDeliveryRound": 0,
                    "avgMessagesSent": 0,
                    "avgSafety": 0,
                    "avgTermination": 0,
                    "totalMessagesSent": 0
                }
    
    with open(file, "r") as f:
        data = json.load(f)
    
    zeros = data["tests"][0]["results"][0]["deliveredMessages"]["0"]
    ones = data["tests"][0]["results"][0]["deliveredMessages"]["1"]
    avgSafety = ((zeros) / (100-t)) * 100 if (100-t) != 0 else 0
    data["tests"][0]["results"][0]["avgSafety"] = round(avgSafety, 2)
    return data["tests"][0]["results"][0]


def update_dict(results, file_name):
    alg, top_type, net_type, net_name, n, k, t, ts, tl = get_info(file_name)
    
    if alg not in X:
        X[alg] = {}
    if top_type not in X[alg]:
        X[alg][top_type] = {}
    if net_type not in X[alg][top_type]:
        X[alg][top_type][net_type] = {}
    if net_name not in X[alg][top_type][net_type]:
        X[alg][top_type][net_type][net_name] = {}
    
    X[alg][top_type][net_type][net_name][f"n{n}_k{k}_t{t}_ts{ts}_tl{tl}"] = results 
    
# save the results in a json file
for f in results_path.iterdir():
    file_name = f.stem 
    
    alg, top_type, net_type, net_name, n, k, t, ts, tl = get_info(file_name)
    results = get_results(f, t)
    
    update_dict(results, file_name)

json.dump(X, open(f"{eval_path}/results_summary_{n}.json", "w"), indent=4)

    