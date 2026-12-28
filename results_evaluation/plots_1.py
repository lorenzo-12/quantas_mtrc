import json 
import matplotlib.pyplot as plt
import numpy as np
import math


RED1 = "#FFCDD2"
RED2 = "#F44336"
RED3 = "#B71C1C"

GREEN1 = "#C8E6C9"
GREEN2 = "#4CAF50"
GREEN3 = "#1B5E20"

BLUE1 = "#BBDEFB"
BLUE2 = "#2196F3"
BLUE3 = "#0D47A1"

ORANGE1 = "#FFE0B2"
ORANGE2 = "#FF9800"
ORANGE3 = "#E65100"

PURPLE1 = "#E1BEE7"
PURPLE2 = "#9C27B0"
PURPLE3 = "#4A148C"

BROWN1 = "#D7CCC8"
BROWN2 = "#795548"
BROWN3 = "#3E2723"

GREY1 = "#F5F5F5"
GREY2 = "#9E9E9E"
GREY3 = "#212121"

FT = 18

#colors = [RED1, GREEN1, BLUE1, RED3, GREEN3, BLUE3]
colors = [RED2, ORANGE2, BLUE2, PURPLE2, GREEN2, BROWN2]
colors_plot = {
    "edge_remover_dolev": RED2,
    "edge_remover_both": ORANGE2,
    "erdos_renyi_dolev": BLUE2,
    "erdos_renyi_both": PURPLE2,
    "random_regular_dolev": GREEN2,
    "random_regular_both": BROWN2,
}

W = 4
H = 4
SKIP = True


def get_ci(data):
    a = 1.0 * np.array(data)
    n = len(a)
    mean = np.mean(a)
    if n < 2:
        return mean, mean, mean
    se = np.std(a, ddof=1) / np.sqrt(n)
    h = se * 1.96  # for 95% confidence
    if SKIP:
        return mean, mean, mean
    return mean, mean - h, mean + h


def get_ts_tl(file_name):
    ts, tl = 0, 0
    tmp = file_name.split("_")
    for i in range(len(tmp)):
        if tmp[i].startswith("ts"):
            ts = int(tmp[i][2:])
        if tmp[i].startswith("tl"):
            tl = int(tmp[i][2:])
    return ts, tl, f"ts{ts}_tl{tl}"


X = {}
    
    
def plot_util(alg, n, k):
    max_val = k*2
    termination = "avgTermination"
    safety = "avgSafety"
    delivery = "avgDeliveryRound"
    msgSent = "avgMessagesSent"
    
    Y = {}
    for top_type in X[alg]:
        Y[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in Y[top_type]:
                    Y[top_type][net_type] = {}
                if t not in Y[top_type][net_type]:
                    # for larger k values we group by ts_tl title
                    Y[top_type][net_type][t] = {} if k >= 5 else []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_"):
                            if k >= 5:
                                ts, tl, title = get_ts_tl(key)
                                if title not in Y[top_type][net_type][t]:
                                    Y[top_type][net_type][t][title] = []
                                Y[top_type][net_type][t][title].append(tmp[key][termination])
                            else:
                                Y[top_type][net_type][t].append(tmp[key][termination])
    
    Z = {}
    for top_type in X[alg]:
        Z[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in Z[top_type]:
                    Z[top_type][net_type] = {}
                if t not in Z[top_type][net_type]:
                    Z[top_type][net_type][t] = {} if k >= 5 else []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_"):
                            if k >= 5:
                                ts, tl, title = get_ts_tl(key)
                                if title not in Z[top_type][net_type][t]:
                                    Z[top_type][net_type][t][title] = []
                                Z[top_type][net_type][t][title].append(tmp[key][safety])
                            else:
                                Z[top_type][net_type][t].append(tmp[key][safety])
                            
    K = {}
    for top_type in X[alg]:
        K[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in K[top_type]:
                    K[top_type][net_type] = {}
                if t not in K[top_type][net_type]:
                    K[top_type][net_type][t] = {} if k >= 5 else []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_"):
                            if k >= 5:
                                ts, tl, title = get_ts_tl(key)
                                if title not in K[top_type][net_type][t]:
                                    K[top_type][net_type][t][title] = []
                                K[top_type][net_type][t][title].append(tmp[key][delivery])
                            else:
                                K[top_type][net_type][t].append(tmp[key][delivery])

    L = {}
    for top_type in X[alg]:
        L[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in L[top_type]:
                    L[top_type][net_type] = {}
                if t not in L[top_type][net_type]:
                    L[top_type][net_type][t] = {} if k >= 5 else []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_"):
                            if k >= 5:
                                ts, tl, title = get_ts_tl(key)
                                if title not in L[top_type][net_type][t]:
                                    L[top_type][net_type][t][title] = []
                                L[top_type][net_type][t][title].append(tmp[key][msgSent])
                            else:
                                L[top_type][net_type][t].append(tmp[key][msgSent])
    
    return Y, Z, K, L


def plot_k3(alg, n):
    termination = "avgTermination"
    safety = "avgSafety"
    delivery = "avgDeliveryRound"
    msgSent = "avgMessagesSent"
    k = 3
    
    Y, Z, K, L = plot_util(alg, n, k)

    fig, axes = plt.subplots(1, 4, figsize=(W*4, H), sharey=False)
    panels = [
        (axes[0], Y, "Liveness - ts1_tl1"),
        (axes[1], Z, "Safety - ts1_tl1"),
        (axes[2], K, "Delivery Round - ts1_tl1"),
        (axes[3], L, "Messages Sent per node \n ts1_tl1")
    ]

    for ax, data, panel_title in panels:
        cnt = 0
        for top_type in data:
            for net_type in data[top_type]:
                x = list(data[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(data[top_type][net_type][t])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_title(panel_title, fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)
        if alg == "dolev" and panel_title == "Messages Sent per node \n ts1_tl1":
            ax.set_yticks([v for v in range(0, 301, 50)])
            ax.set_ylim(0, 300)
        elif alg == "cpa" and panel_title == "Messages Sent per node \n ts1_tl1":
            ax.set_yticks([v for v in range(0, 25, 5)])
            ax.set_ylim(0, 25)

    axes[0].set_ylabel(f"AvgLiveness (%)", fontsize=FT)
    axes[1].set_ylabel(f"{safety} (%)", fontsize=FT)
    axes[2].set_ylabel(f"Avg Delivery", fontsize=FT)
    axes[3].set_ylabel(f"Avg Msgs sent", fontsize=FT)
    handles, labels = axes[0].get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.98),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.60, wspace=0.5)

    plt.savefig(
        f"plots/{alg}_n{n}_k{k}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()
        

def plot_k5(alg, n):
    k = 5    
    Y, Z, K, L = plot_util(alg, n, k)
    
    combinations = ["ts3_tl1", "ts2_tl2", "ts1_tl3"]
    fig, axes = plt.subplots(len(combinations), 4, figsize=(W*4, H*len(combinations)), sharey=False)

    for row, combination in enumerate(combinations):
        # Termination column (left)
        ax = axes[row, 0]
        cnt = 0
        for top_type in Y:
            for net_type in Y[top_type]:
                x = list(Y[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(Y[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Liveness (%)", fontsize=FT)
        ax.set_title(f"Liveness - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)

        # Safety column (right)
        ax = axes[row, 1]
        cnt = 0
        for top_type in Z:
            for net_type in Z[top_type]:
                x = list(Z[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(Z[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                ax.plot(x, y, label=f"{top_type}_{net_type}", color=colors[cnt])
                ax.fill_between(x, y_low, y_high, color=colors[cnt], alpha=0.18)
                cnt += 1

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Safety (%)", fontsize=FT)
        ax.set_title(f"Safety - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)
        
        # Delivery Round column (right)
        ax = axes[row, 2]
        cnt = 0
        for top_type in K:
            for net_type in K[top_type]:
                x = list(K[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(K[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                ax.plot(x, y, label=f"{top_type}_{net_type}", color=colors[cnt])
                ax.fill_between(x, y_low, y_high, color=colors[cnt], alpha=0.18)
                cnt += 1
        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Delivery Rounds", fontsize=FT)
        ax.set_title(f"Delivery Round - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)
        
        # Messages Sent column (right)
        ax = axes[row, 3]
        cnt = 0
        for top_type in L:
            for net_type in L[top_type]:
                x = list(L[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(L[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Messages Sent", fontsize=FT)
        ax.set_title(f"Avg Messages Sent \nper Node - {combination}", fontsize=FT)
        ax.set_xticks([t for t in x])
        ax.grid(True)
        if alg == "dolev":
            ax.set_yticks([v for v in range(0, 2001, 500)])
            ax.set_ylim(0, 2100)
        elif alg == "cpa":
            ax.set_yticks([v for v in range(0, 25, 5)])
            ax.set_ylim(0, 25)

    handles, labels = axes[0, 0].get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.995),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.87, wspace=0.5, hspace=0.5)

    plt.savefig(
        f"plots/{alg}_n{n}_k{k}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()


def plot_k7(alg, n):
    k = 7    
    Y, Z, K, L = plot_util(alg, n, k)
    
    combinations = ["ts5_tl1", "ts4_tl2", "ts3_tl3", "ts2_tl4", "ts1_tl5"]
    fig, axes = plt.subplots(len(combinations), 4, figsize=(W*4, H*len(combinations)), sharey=False)

    for row, combination in enumerate(combinations):
        # Termination column (left)
        ax = axes[row, 0]
        cnt = 0
        for top_type in Y:
            for net_type in Y[top_type]:
                x = list(Y[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(Y[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Liveness (%)", fontsize=FT)
        ax.set_title(f"Liveness - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)

        # Safety column (right)
        ax = axes[row, 1]
        cnt = 0
        for top_type in Z:
            for net_type in Z[top_type]:
                x = list(Z[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(Z[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("Avg Safety (%)", fontsize=FT)
        ax.set_title(f"Safety - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)
        
    
        # Delivery Round column (right)
        ax = axes[row, 2]
        cnt = 0
        for top_type in K:
            for net_type in K[top_type]:
                x = list(K[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(K[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
                
        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("avg Delivery Rounds", fontsize=FT)
        ax.set_title(f"Delivery Round - {combination}", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in x])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylim(0, 110)
        
    
    # Messages Sent column (right)
        ax = axes[row, 3]
        cnt = 0
        for top_type in L:
            for net_type in L[top_type]:
                x = list(L[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(L[top_type][net_type][t][combination])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}"
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=label_tmp, color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_ylabel("avg Msgs sent", fontsize=FT)
        ax.set_title(f"Avg Msgs Sent \nper Node - {combination}", fontsize=FT)
        ax.set_xticks([t for t in x])
        ax.grid(True)
        if alg == "dolev":
            ax.set_yticks([v for v in range(0, 5001, 1000)])
            ax.set_ylim(0, 5100)
        elif alg == "cpa":
            ax.set_yticks([v for v in range(0, 25, 5)])
            ax.set_ylim(0, 25)

    handles, labels = axes[0, 0].get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.995),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.90, hspace=0.5, wspace=0.5)

    plt.savefig(
        f"plots/{alg}_n{n}_k{k}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()
    

""" with open("results_summary_50.json", "r") as f:
    X = json.load(f)
plot_k3("dolev", 50)
plot_k5("dolev", 50)
plot_k7("dolev", 50)
plot_k3("cpa", 50)
plot_k5("cpa", 50)
plot_k7("cpa", 50) """

with open("results_summary_100.json", "r") as f:
    X = json.load(f)
plot_k3("dolev", 100)
plot_k5("dolev", 100)
plot_k7("dolev", 100)
plot_k3("cpa", 100)
plot_k5("cpa", 100)
plot_k7("cpa", 100)