import json 
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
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

FT = 16

#colors = [RED1, GREEN1, BLUE1, RED3, GREEN3, BLUE3]
colors = [RED2, ORANGE2, BLUE2, PURPLE2, GREEN2, BROWN2]
colors_plot = {
    "edge_remover_dolev": RED2,
    "edge_remover_cpa": ORANGE2,
    "erdos_renyi_dolev": BLUE2,
    "erdos_renyi_cpa": PURPLE2,
    "random_regular_dolev": GREEN2,
    "random_regular_cpa": BROWN2,
}


W = 4
H = 3
SKIP = False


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
    
def plot_util(alg, n, k, ts=1, tl=1):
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
                    Y[top_type][net_type][t] = []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_ts{ts}_tl{tl}"):
                            Y[top_type][net_type][t].append(tmp[key][termination])
    
    Z = {}
    for top_type in X[alg]:
        Z[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in Z[top_type]:
                    Z[top_type][net_type] = {}
                if t not in Z[top_type][net_type]:
                    Z[top_type][net_type][t] = []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_ts{ts}_tl{tl}"):
                            Z[top_type][net_type][t].append(tmp[key][safety])
                            
    K = {}
    for top_type in X[alg]:
        K[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in K[top_type]:
                    K[top_type][net_type] = {}
                if t not in K[top_type][net_type]:
                    K[top_type][net_type][t] = []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_ts{ts}_tl{tl}"):
                            K[top_type][net_type][t].append(tmp[key][delivery])

    L = {}
    for top_type in X[alg]:
        L[top_type] = {}
        for t in range(1,max_val):
            for net_type in X[alg][top_type]:
                if net_type not in L[top_type]:
                    L[top_type][net_type] = {}
                if t not in L[top_type][net_type]:
                    L[top_type][net_type][t] = []
                for net_name in X[alg][top_type][net_type]:
                    for key in X[alg][top_type][net_type][net_name]:
                        tmp = X[alg][top_type][net_type][net_name]
                        if key.startswith(f"n{n}_k{k}_t{t}_ts{ts}_tl{tl}"):
                            L[top_type][net_type][t].append(tmp[key][msgSent])
    
    return Y, Z, K, L

def plot_k3(n, ts=1, tl=1):
    termination = "avgTermination"
    safety = "avgSafety"
    delivery = "avgDeliveryRound"
    msgSent = "avgMessagesSent"
    k = 3
    
    # create 3 rows and 3 columns with gridspec for centered row 3
    fig = plt.figure(figsize=(W*3, H*3))
    gs = gridspec.GridSpec(3, 6, figure=fig, hspace=0.6, wspace=1.3)
    
    # Create axes array
    axes = [[None for _ in range(3)] for _ in range(3)]
    
    # Row 0-1: 3 plots each, spanning 2 columns each
    for row in range(2):
        for col in range(3):
            axes[row][col] = fig.add_subplot(gs[row, col*2:(col+1)*2])
    
    # Row 2: 2 plots centered (columns 1-3 and 3-5)
    axes[2][0] = fig.add_subplot(gs[2, 1:3])  # CPA messages
    axes[2][1] = fig.add_subplot(gs[2, 3:5])  # Dolev messages
    
    algs = ["cpa", "dolev"]

    # Plot first two rows: liveness, safety, delivery for each algorithm
    for row_idx, alg in enumerate(algs):
        # rebuild data structures for the current algorithm
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        
        col_panels = [
            (Y, f"Liveness"),
            (Z, f"Safety"),
            (K, f"Delivery Time")
        ]

        # plot columns for this row / algorithm
        for col_idx, (data, panel_title) in enumerate(col_panels):
            ax = axes[row_idx][col_idx]
            cnt = 0
            last_x = [1,2,3,4,5]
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
                    label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                    color_tmp = colors_plot.get(label_tmp, colors[cnt])
                    ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                    ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                    cnt += 1
                    last_x = x

            ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
            ax.set_title(f"{panel_title} ({alg}_alg)", fontsize=FT)
            ax.grid(True)
            ax.set_xticks([t for t in last_x])
            ax.set_yticks([0, 25, 50, 75, 100])
            ax.set_ylim(0, 110)

    # Plot third row: messages per node for both algorithms
    for col_idx, alg in enumerate(algs):
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        ax = axes[2][col_idx]
        cnt = 0
        last_x = [1,2,3,4,5]
        for top_type in L:
            for net_type in L[top_type]:
                x = list(L[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(L[top_type][net_type][t])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
                last_x = x

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_title(f"Communication Cost ({alg}_alg)", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in last_x])
        if alg == "dolev":
            ax.set_yticks([v for v in range(0, 301, 50)])
            ax.set_ylim(0, 300)
        elif alg == "cpa":
            ax.set_yticks([v for v in range(0, 31, 5)])
            ax.set_ylim(0, 30)

    # set column y-labels (leftmost column) and shared labels per column
    axes[0][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[0][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[0][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[1][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[1][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[1][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[2][0].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)
    axes[2][1].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)

    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.95),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.80)
    
    # Increase horizontal spacing between last-row plots
    offset = 0.025

    for col, direction in enumerate([-1, 1]):
        ax = axes[2][col]
        pos = ax.get_position()
        ax.set_position([
            pos.x0 + direction * offset,
            pos.y0,
            pos.width,
            pos.height
        ])

    plt.savefig(
        f"plots_test/all_algs_n{n}_k{k}_ts{ts}_tl{tl}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()
    

def plot_k5(n, ts=3, tl=1):
    termination = "avgTermination"
    safety = "avgSafety"
    delivery = "avgDeliveryRound"
    msgSent = "avgMessagesSent"
    k = 5
    
    # create 3 rows and 3 columns with gridspec for centered row 3
    fig = plt.figure(figsize=(W*3, H*3))
    gs = gridspec.GridSpec(3, 6, figure=fig, hspace=0.6, wspace=1.3)
    
    # Create axes array
    axes = [[None for _ in range(3)] for _ in range(3)]
    
    # Row 0-1: 3 plots each, spanning 2 columns each
    for row in range(2):
        for col in range(3):
            axes[row][col] = fig.add_subplot(gs[row, col*2:(col+1)*2])
    
    # Row 2: 2 plots centered (columns 1-3 and 3-5)
    axes[2][0] = fig.add_subplot(gs[2, 1:3])  # CPA messages
    axes[2][1] = fig.add_subplot(gs[2, 3:5])  # Dolev messages
    
    algs = ["cpa", "dolev"]

    # Plot first two rows: liveness, safety, delivery for each algorithm
    for row_idx, alg in enumerate(algs):
        # rebuild data structures for the current algorithm
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        
        col_panels = [
            (Y, f"Liveness"),
            (Z, f"Safety"),
            (K, f"Delivery Time")
        ]

        # plot columns for this row / algorithm
        for col_idx, (data, panel_title) in enumerate(col_panels):
            ax = axes[row_idx][col_idx]
            cnt = 0
            last_x = [1,2,3,4,5,6,7,8,9]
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
                    label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                    color_tmp = colors_plot.get(label_tmp, colors[cnt])
                    ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                    ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                    cnt += 1
                    last_x = x

            ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
            ax.set_title(f"{panel_title} ({alg}_alg)", fontsize=FT)
            ax.grid(True)
            ax.set_xticks([t for t in last_x])
            ax.set_yticks([0, 25, 50, 75, 100])
            ax.set_ylim(0, 110)

    # Plot third row: messages per node for both algorithms
    for col_idx, alg in enumerate(algs):
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        ax = axes[2][col_idx]
        cnt = 0
        last_x = [1,2,3,4,5,6,7,8,9]
        for top_type in L:
            for net_type in L[top_type]:
                x = list(L[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(L[top_type][net_type][t])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
                last_x = x

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_title(f"Communication Cost ({alg}_alg)", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in last_x])
        if alg == "dolev":
            ax.set_yticks([v for v in range(0, 2001, 500)])
            ax.set_ylim(0, 2100)
            if ts == 1 and tl == 3:
                ax.set_yticks([v for v in range(0, 201, 50)])
                ax.set_ylim(0, 210)
        elif alg == "cpa":
            ax.set_yticks([v for v in range(0, 31, 5)])
            ax.set_ylim(0, 30)

    # set column y-labels (leftmost column) and shared labels per column
    axes[0][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[0][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[0][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[1][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[1][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[1][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[2][0].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)
    axes[2][1].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)

    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.95),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.80)
    
    # Increase horizontal spacing between last-row plots
    offset = 0.025

    for col, direction in enumerate([-1, 1]):
        ax = axes[2][col]
        pos = ax.get_position()
        ax.set_position([
            pos.x0 + direction * offset,
            pos.y0,
            pos.width,
            pos.height
        ])

    plt.savefig(
        f"plots_test/all_algs_n{n}_k{k}_ts{ts}_tl{tl}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()
    


def plot_k7(n, ts=5, tl=1):
    termination = "avgTermination"
    safety = "avgSafety"
    delivery = "avgDeliveryRound"
    msgSent = "avgMessagesSent"
    k = 7
    
    # create 3 rows and 3 columns with gridspec for centered row 3
    fig = plt.figure(figsize=(W*3, H*3))
    gs = gridspec.GridSpec(3, 6, figure=fig, hspace=0.6, wspace=1.3)
    
    # Create axes array
    axes = [[None for _ in range(3)] for _ in range(3)]
    
    # Row 0-1: 3 plots each, spanning 2 columns each
    for row in range(2):
        for col in range(3):
            axes[row][col] = fig.add_subplot(gs[row, col*2:(col+1)*2])
    
    # Row 2: 2 plots centered (columns 1-3 and 3-5)
    axes[2][0] = fig.add_subplot(gs[2, 1:3])  # CPA messages
    axes[2][1] = fig.add_subplot(gs[2, 3:5])  # Dolev messages
    
    algs = ["cpa", "dolev"]

    # Plot first two rows: liveness, safety, delivery for each algorithm
    for row_idx, alg in enumerate(algs):
        # rebuild data structures for the current algorithm
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        
        col_panels = [
            (Y, f"Liveness"),
            (Z, f"Safety"),
            (K, f"Delivery Time")
        ]

        # plot columns for this row / algorithm
        for col_idx, (data, panel_title) in enumerate(col_panels):
            ax = axes[row_idx][col_idx]
            cnt = 0
            last_x = [1,2,3,4,5,6,7,8,9]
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
                    label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                    color_tmp = colors_plot.get(label_tmp, colors[cnt])
                    ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                    ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                    cnt += 1
                    last_x = x

            ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
            ax.set_title(f"{panel_title} ({alg}_alg)", fontsize=FT)
            ax.grid(True)
            ax.set_xticks([t for t in last_x])
            ax.set_yticks([0, 25, 50, 75, 100])
            ax.set_ylim(0, 110)

    # Plot third row: messages per node for both algorithms
    for col_idx, alg in enumerate(algs):
        Y, Z, K, L = plot_util(alg, n, k, ts=ts, tl=tl)
        ax = axes[2][col_idx]
        cnt = 0
        last_x = [1,2,3,4,5,6,7,8,9]
        for top_type in L:
            for net_type in L[top_type]:
                x = list(L[top_type][net_type].keys())
                y = []
                y_low = []
                y_high = []
                for t in x:
                    mean, low, high = get_ci(L[top_type][net_type][t])
                    y.append(mean)
                    y_low.append(low)
                    y_high.append(high)
                label_tmp = f"{top_type}_{net_type}".replace("both", "cpa")
                color_tmp = colors_plot.get(label_tmp, colors[cnt])
                ax.plot(x, y, label=f"{label_tmp}_top", color=color_tmp)
                ax.fill_between(x, y_low, y_high, color=color_tmp, alpha=0.18)
                cnt += 1
                last_x = x

        ax.set_xlabel("Byzantine nodes (f)", fontsize=FT)
        ax.set_title(f"Communication Cost ({alg}_alg)", fontsize=FT)
        ax.grid(True)
        ax.set_xticks([t for t in last_x])
        if alg == "dolev":
            ax.set_yticks([v for v in range(0, 5001, 1000)])
            ax.set_ylim(0, 5100)
            if ts == 1 and tl == 5:
                ax.set_yticks([v for v in range(0, 201, 20)])
                ax.set_ylim(0, 210)
        elif alg == "cpa":
            ax.set_yticks([v for v in range(0, 31, 5)])
            ax.set_ylim(0, 30)

    # set column y-labels (leftmost column) and shared labels per column
    axes[0][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[0][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[0][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[1][0].set_ylabel(f"Avg Liveness (%)", fontsize=FT)
    axes[1][1].set_ylabel(f"avg Correct \nDeliveries (%)", fontsize=FT)
    axes[1][2].set_ylabel(f"Avg Delivery \nRound", fontsize=FT)

    axes[2][0].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)
    axes[2][1].set_ylabel(f"Avg Msgs sent\n Per Node", fontsize=FT)

    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.95),
        ncol=3,
        frameon=True,
        fontsize=FT
    )

    fig.subplots_adjust(top=0.80)
    
    # Increase horizontal spacing between last-row plots
    offset = 0.025

    for col, direction in enumerate([-1, 1]):
        ax = axes[2][col]
        pos = ax.get_position()
        ax.set_position([
            pos.x0 + direction * offset,
            pos.y0,
            pos.width,
            pos.height
        ])

    plt.savefig(
        f"plots_test/all_algs_n{n}_k{k}_ts{ts}_tl{tl}.pdf",
        dpi=900,
        bbox_inches="tight"
    )
    plt.close()
        


    
""" with open("results_summary_50.json", "r") as f:
    X = json.load(f)
plot_k3(50, ts=1, tl=1)
plot_k5(50, ts=3, tl=1)
plot_k7(50, ts=5, tl=1)
plot_k3(50, ts=1, tl=1)
plot_k5(50, ts=1, tl=3)
plot_k7(50, ts=1, tl=5) """

with open("results_summary_100.json", "r") as f:
    X = json.load(f)
plot_k3(100, ts=1, tl=1)

plot_k5(100, ts=3, tl=1)
plot_k5(100, ts=1, tl=3)

plot_k7(100, ts=5, tl=1)
plot_k7(100, ts=1, tl=5)
plot_k7(100, ts=3, tl=3)