import json
import os 
import pathlib 

topologies_dir = pathlib.Path(__file__).parent / "quantas" / "topologies_100_test"
results_dir = pathlib.Path(__file__).parent / "results_100"

x = set()
for f in results_dir.iterdir():
    if not f.is_file() or not f.suffix == ".json":
        continue
    
    # check if the file is empty
    if os.stat(f).st_size == 0:
        print(f"deleting {f.name}...")
        os.remove(f)
        continue
    
    x.add(f.stem)

y = []

aaa = topologies_dir.iterdir()
aaa = sorted(aaa, key=lambda f: f.stem)

for json_file in aaa:
    if not json_file.is_file() or not json_file.suffix == ".json" or "pk" in json_file.stem:
        print(f"Deleting {json_file.name}...")
        os.remove(json_file)
        continue
    
    js = json.load(open(json_file, "r", encoding="utf-8"))
    tmp = {}
    tmp["algorithms"] = js["algorithms"]
    tmp["experiments"] = []
    for exp in js["experiments"]:
        log_file = exp["logFile"].replace("results_100/", "").replace(".json","")
        if log_file not in x:
            tmp["experiments"].append(exp)
        else:
            print(f"Skipping {log_file}...")
    
    if len(tmp["experiments"]) > 0:
        print(f"Writing {json_file.name} with {len(tmp['experiments'])} experiments...")
        with open(json_file, "w", encoding="utf-8") as file_handle:
            json.dump(tmp, file_handle, indent=4)
        y.append(json_file.stem)
    else:
        print(f"Deleting {json_file.name}...")
        os.remove(json_file)
    

""" y.sort()
for z in y:
    print(z) """
    


    