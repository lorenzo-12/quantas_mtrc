import argparse
import json
import os

parser = argparse.ArgumentParser()
parser.add_argument(
    "experiment_file",
    nargs="?",
    default="exp_1.sh",
    help="Path to the JSON file to load",
)
parser.add_argument(
    "--n",
    type=int,
    default=100,
    help="number of nodes in the topology n{n}",
)
args = parser.parse_args()


js_file = f"experiment_runned_{args.n}.json"

if os.path.exists(js_file):
    with open(js_file, "r", encoding="utf-8") as file_handle:
        experiment_runned = json.load(file_handle)
else:
    experiment_runned = []

experiment_runned.append(args.experiment_file)
with open(js_file, "w", encoding="utf-8") as file_handle:
    json.dump(experiment_runned, file_handle, indent=4)






