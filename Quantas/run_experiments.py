import pathlib
import argparse
import json
import subprocess
import sys
import os

parser = argparse.ArgumentParser()
parser.add_argument(
    "--n",
    type=int,
    default=100,
    help="Run only topologies whose name contains n{n}",
)
parser.add_argument(
    "--t",
    type=str,
    default="",
    help="Run only topologies whose name contains t{t}",
)
args = parser.parse_args()

print(f"Running script with n={args.n}, t={args.t}...")

TOPOLOGIES_DIR = pathlib.Path(__file__).parent / "quantas" / f"topologies_{args.n}_test"
RESULTS_DIR = pathlib.Path(__file__).parent / f"results_{args.n}"

# max runtime per topology (seconds)
TIMEOUT_SECONDS = 60 * 60 * 2  # 2 hours

def get_topology_files():
    return [f for f in TOPOLOGIES_DIR.iterdir() if f.is_file() and f.suffix == ".json"]

def get_topology_runned():
    js_file = f"experiment_runned_{args.n}.json"
    with open(js_file, "r", encoding="utf-8") as file_handle:
        experiment_runned = json.load(file_handle)
    return experiment_runned
    
def get_corresponding_script_file(result_file):
    tmp = ""
    if "both" in result_file.stem:
        tmp = result_file.stem.split("_both")[0]
    if "dolev" in result_file.stem:
        tmp = result_file.stem.split("_dolev")[0]
    
    x = tmp.split("_")
    script_file = f"{x[0]}_{x[1]}_n{x[2]}_k{x[3]}_t{x[4]}"
    return script_file

def run_scripts():
    cnt_git = 0
    #create results directory if it doesn't exist
    if not RESULTS_DIR.exists():
        RESULTS_DIR.mkdir()
    
    topology_files = get_topology_files()
    topology_already_runned = get_topology_runned()
    
    topology_files.sort(key=lambda f: f.stem)
    print(f"Found {len(topology_files)} topology files.")
    tmp_cnt = 0
    
    for topology_file in topology_files:
        if f"n{args.n}" not in topology_file.stem:
            continue
        
        if args.t != "" and f"{args.t}" not in topology_file.stem:
            continue
        
        if topology_file.name in topology_already_runned:
            print(f"----{topology_file.name}")
            continue
            
        if topology_file.stem in topology_already_runned:
            #print(f"----{topology_file.name}")
            continue
            
        tmp_cnt += 1
        print(f"Running topology {topology_file.name}...")

        try:
            try:
                subprocess.run(
                    ["make", "run", f"INPUTFILE=quantas/topologies_{args.n}_test/{topology_file.name}"],
                    check=True,
                    timeout=TIMEOUT_SECONDS,
                )
            except subprocess.TimeoutExpired:
                print(f"Timeout: {topology_file.name} exceeded {TIMEOUT_SECONDS // 60} minutes, skipping.")
                continue
            except subprocess.CalledProcessError as e:
                print(f"make run failed for {topology_file.name}: {e}")
                continue

            # only run update_list.py if make run finished successfully
            try:
                subprocess.run(
                    [sys.executable, "update_list.py", topology_file.stem, "--n", str(args.n)],
                    check=True,
                )
            except subprocess.CalledProcessError as e:
                print(f"update_list failed for {topology_file.name}: {e}")
                continue

            os.system("clear")
            """
            cnt_git += 1
            if (cnt_git % 10 == 0):
                os.system("git add .")
                os.system(f'git commit -m "Update experiment {topology_file.name}"')
                os.system("git push")
            """
        except KeyboardInterrupt:
            print("\nInterrupted by user. Stopping execution.")
            sys.exit(130)
    
    print(f"Topology to run {tmp_cnt} out of {len(topology_files)}")  
    
run_scripts()
