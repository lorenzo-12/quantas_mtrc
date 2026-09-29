import json 


X = {}
with open("results_summary_50.json", "r") as f:
    X = json.load(f)
    

msg_sent_cpa = []
msg_sent_dolev = []
for alg in X:
    for top_type in X[alg]:
        for net_type in X[alg][top_type]:
            for net_name in X[alg][top_type][net_type]:
                for config, results in X[alg][top_type][net_type][net_name].items():
                    if alg == "cpa":
                        msg_sent_cpa.append(results["avgMessagesSent"])
                    if alg == "dolev":
                        msg_sent_dolev.append(results["avgMessagesSent"])

print(f"Max messages sent for CPA: {max(msg_sent_cpa)}")
print(f"Min messages sent for CPA: {min(msg_sent_cpa)}")
print(f"Avg messages sent for CPA: {sum(msg_sent_cpa)/len(msg_sent_cpa)}")


print(f"Max messages sent for Dolev: {max(msg_sent_dolev)}")
print(f"Min messages sent for Dolev: {min(msg_sent_dolev)}")                   
print(f"Avg messages sent for Dolev: {sum(msg_sent_dolev)/len(msg_sent_dolev)}") 