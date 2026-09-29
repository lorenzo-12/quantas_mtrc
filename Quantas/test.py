import json
import os 
import pathlib 

topologies_dir = pathlib.Path(__file__).parent / "quantas" / "topologies_100"
cpa_topologies = [f for f in os.listdir(topologies_dir) if (f.endswith('.json') and f.startswith('cpa'))]

def get_json(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def save_json(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

for top in cpa_topologies:
    file_path = topologies_dir / top
    topology_data = get_json(file_path)
    topology_data["algorithms"] = ["PK_CPAPeer/PK_CPAPeer.cpp"]
    experiments = topology_data.get("experiments", [])
    for exp in experiments:
        exp["logFile"] = exp["logFile"].replace("results_100/", "pk_results_100/")
        exp["parameters"]["logFile"] = exp["parameters"]["logFile"].replace("results_100/", "pk_results_100/")
        exp["parameters"]["initialPeerType"] = "PK_CPAPeer"
    
    save_file_path = topologies_dir / f"pk_{top}"
    save_json(save_file_path, topology_data)


    