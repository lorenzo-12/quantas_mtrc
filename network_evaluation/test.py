import json 
import pathlib

NETS = pathlib.Path(__file__).parent / "nets"
EDGE_REMOVER = NETS / "edge_remover"
ERDOS_RENYI = NETS / "erdos_renyi"
RANDOM_REGULAR = NETS / "random_regular"

# all files in EDGE_REMOVER dir
X = []
X_BOTH =  EDGE_REMOVER.glob("both_100_7/*.json")
X_DOLEV = EDGE_REMOVER.glob("dolev_100_7/*.json")

# all files in ERDOS_RENYI dir
Y = []
Y_BOTH = ERDOS_RENYI.glob("both_100_7_0.22/*.json")
Y_DOLEV = ERDOS_RENYI.glob("dolev_100_7_0.12/*.json")

# all files in RANDOM_REGULAR dir
Z = []
Z_BOTH = RANDOM_REGULAR.glob("both_100_7_20/*.json")
Z_DOLEV = RANDOM_REGULAR.glob("dolev_100_7_10/*.json")

def avg(lst,start, end):
    return sum(lst[start:end]) / len(lst[start:end]) if lst[start:end] else 0

def get_total_edges(net_json):
    total_edges = 0
    for node in net_json["nodes"]:
        total_edges += len(node["neighbors"])
    return int(total_edges/2)

def get_json_file(file):
    with open(file) as f:
        return json.load(f)

for file in X_BOTH:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    X.append(total_edges)

for file in X_DOLEV:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    X.append(total_edges) 
    
for file in Y_BOTH:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    Y.append(total_edges)

for file in Y_DOLEV:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    Y.append(total_edges)

for file in Z_BOTH:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    Z.append(total_edges)

for file in Z_DOLEV:
    net_json = get_json_file(file)
    total_edges = get_total_edges(net_json)
    Z.append(total_edges)


print(f"EDGE_REMOVER: {avg(X, 0, len(X))} - {avg(X, 0, 10)} - {avg(X, 10, 20)}")
print(f"ERDOS_RENYI: {avg(Y, 0, len(Y))} - {avg(Y, 0, 10)} - {avg(Y, 10, 20)}")
print(f"RANDOM_REGULAR: {avg(Z, 0, len(Z))} - {avg(Z, 0, 10)} - {avg(Z, 10, 20)}")
