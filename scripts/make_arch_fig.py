"""Generate publication-grade vector architecture diagram (Fig. 1) for the Renewable Energy CoLT-MALIBO manuscript."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman"],
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def box(ax, x, y, w, h, title, body, fc, ec, title_color="#111827", lw=1.5, title_fs=9.0, body_fs=7.9):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.008,rounding_size=0.016",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(patch)
    if body:
        ax.text(x + w / 2, y + h - 0.016, title, ha="center", va="top",
                fontsize=title_fs, fontweight="bold", color=title_color, zorder=4)
        ax.text(x + w / 2, y + (h - 0.036) / 2, body, ha="center", va="center",
                fontsize=body_fs, color="#1F2937", linespacing=1.32, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_fs, fontweight="bold", color=title_color, zorder=4)


def arrow(ax, x0, y0, x1, y1, color="#374151", lw=1.5, rad=0.0, ls="-", label=None, lx=0, ly=0, lfs=7.5):
    arr = FancyArrowPatch(
        (x0, y0), (x1, y1),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=5.5,head_width=3.3",
        color=color, linewidth=lw, linestyle=ls, zorder=5
    )
    ax.add_patch(arr)
    if label:
        ax.text(lx, ly, label, ha="center", va="center", fontsize=lfs, color=color,
                fontweight="bold", bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.92), zorder=6)


def main():
    fig, ax = plt.subplots(figsize=(12.2, 6.0))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # Stage 1 container (top-left)
    s1 = FancyBboxPatch((0.010, 0.565), 0.270, 0.415, boxstyle="round,pad=0.008,rounding_size=0.018",
                        facecolor="#EFF6FF", edgecolor="#93C5FD", linewidth=1.2, linestyle="--", zorder=1)
    ax.add_patch(s1)
    ax.text(0.145, 0.968, "Stage 1: Zero-Leakage Offline Meta-Training", ha="center", va="top",
            fontsize=8.6, fontweight="bold", color="#1D4ED8", zorder=2)

    # Benchmarks container (bottom-left)
    s3 = FancyBboxPatch((0.010, 0.030), 0.270, 0.505, boxstyle="round,pad=0.008,rounding_size=0.018",
                        facecolor="#FFF7ED", edgecolor="#FDBA74", linewidth=1.2, linestyle="--", zorder=1)
    ax.add_patch(s3)
    ax.text(0.145, 0.522, "Held-Out Engineering Benchmarks", ha="center", va="top",
            fontsize=8.6, fontweight="bold", color="#C2410C", zorder=2)

    # Stage 2 container (right)
    s2 = FancyBboxPatch((0.315, 0.030), 0.675, 0.950, boxstyle="round,pad=0.008,rounding_size=0.018",
                        facecolor="#F0FDF4", edgecolor="#86EFAC", linewidth=1.2, linestyle="--", zorder=1)
    ax.add_patch(s2)
    ax.text(0.652, 0.968, r"Stage 2: Online CoLT-MALIBO Closed-Loop Optimization ($\mathrm{NFE}=300$, Bit-Exact $n_{\mathrm{init}}=15$)",
            ha="center", va="top", fontsize=8.8, fontweight="bold", color="#15803D", zorder=2)

    # --- Stage 1 boxes ---
    box(ax, 0.024, 0.775, 0.242, 0.150,
        "Multi-Task Meta-Dataset",
        "2D: 250 tasks (5 airfoils $\\neq$ B737B)\n3D: 100 tidal tasks ($V$, TSR, pitch $\\neq$ test)\nFeasible-Anchored LFBO Standardization",
        "#FFFFFF", "#2563EB", "#1E40AF")

    box(ax, 0.024, 0.585, 0.242, 0.145,
        "Shared Neural Prior (ResFFN)",
        "4-layer 64-unit ELU ResFFN ($d=50$)\nRank-KS + Frobenius-Cov $\\mathcal{N}(0,I)$ Reg.\nZero-Leakage Frozen Features $\\phi(\\mathbf{x})$",
        "#FFFFFF", "#2563EB", "#1E40AF")

    arrow(ax, 0.145, 0.775, 0.145, 0.730, color="#2563EB")

    # --- Benchmarks boxes ---
    box(ax, 0.024, 0.340, 0.242, 0.145,
        "2D Airfoil ($D = 18$ Kulfan CST)",
        "Boeing 737B ($Re=5.5\\times 10^6$, $\\alpha=2.0^\\circ$)\nMax $L/D$ | 10 Industrial Constraints\nNeuralFoil xxxlarge + Watertight STL",
        "#FFFFFF", "#EA580C", "#9A3412")

    box(ax, 0.024, 0.155, 0.242, 0.155,
        "3D Tidal Turbine ($D = 63$ B-Spline)",
        "Bahaj (2007) 0.8 m Marine Rotor\n$V_\\infty=1.73$ m/s, $\\mathrm{TSR}=5.0$, $\\theta_{\\mathrm{hub}}=25^\\circ$\n31-Cosine BEM | $T \\leq 1.15\\,T_0$ | STL",
        "#FFFFFF", "#EA580C", "#9A3412")

    box(ax, 0.024, 0.050, 0.242, 0.075,
        r"Strict Feasible Gating: $(y_t,\, c_t \in \{0,1\})$",
        "", "#FFEDD5", "#EA580C", "#9A3412", title_fs=8.1)

    # --- Stage 2 clean 3-row x 2-col layout with clear central gutter x in [0.635, 0.680] ---
    # Row 1 (y=0.73..0.92): Surrogate & Con-TR
    box(ax, 0.335, 0.735, 0.295, 0.195,
        "1. Feasible-Anchored LFBO & Laplace TS",
        "Scale-invariant cap: $y_{\\mathrm{cap}} = \\max(Y_f) + 0.5\\,\\Delta_f$\nDynamic quantile annealing: $\\gamma(t): 1/3 \\to 0.15$\nLaplace posterior: $\\hat{\\mathbf{z}} \\sim \\mathcal{N}(\\mathbf{z}_{\\mathrm{MAP}},\\, \\tau_{\\mathrm{TS}}^2 H^{-1})$\n+ 70/30 early-stopped residual GBDT $u_{\\mathrm{GB}}(\\mathbf{x}; \\hat{\\mathbf{z}})$",
        "#FFFFFF", "#059669", "#065F46")

    box(ax, 0.675, 0.735, 0.295, 0.195,
        "2. Con-TR: Empirical-Bayes Feasibility",
        "Beta$(1,3)$ OOD prior: $p_0(t) = (k_{\\mathrm{post}}+1)/(n_{\\mathrm{post}}+4)$\nMatérn-5/2 kernel posterior $\\hat{p}_{\\mathrm{feas}}(\\mathbf{x})$ ($\\ell_f=0.35$)\nSoft-capped c-LFBO ($\\tau_f=0.55$, $\\beta=2.0$):\n$\\alpha(\\mathbf{x}) = \\sigma(\\tilde{u}_{\\mathrm{GB}})\\cdot \\min(\\hat{p}_{\\mathrm{feas}}/\\tau_f,\\, 1)^\\beta$",
        "#FFFFFF", "#0D9488", "#115E59")

    # Row 2 (y=0.455..0.670): Obj-TR & LLM
    box(ax, 0.335, 0.455, 0.295, 0.215,
        "3. Obj-TR: Adaptive Trust-Region Box",
        "Local hypercube $[\\mathbf{x}_{\\mathrm{best}} - L/2,\\, \\mathbf{x}_{\\mathrm{best}} + L/2]$\nSparse perturbation mask $p = \\min(20/D,\\, 1)$\n5,120 candidates (70% TR + 30% LLM tube)\nFeasibility-aware contraction:\nInfeasible $\\to +2$ fails | Feasible miss $\\to +1$",
        "#FFFFFF", "#16A34A", "#14532D")

    box(ax, 0.675, 0.455, 0.295, 0.215,
        "4. Stagnation-Adaptive Live LLM Control",
        "Local Qwen3.8-27B-FP8 (Step 16 & stag $\\geq 10$)\nZero-leakage diagnostics $\\to$ physical modes\n(4D airfoil / 12D root-mid-tip blade + BEM sign)\nZero-NFE backtracking + feasibility-gated tube\nTransient 12-step bounds on $(L_{\\mathrm{mult}}, \\tau_{\\mathrm{TS}}, p)$",
        "#FAF5FF", "#9333EA", "#581C87")

    # Row 3 (y=0.205..0.370): Candidate Selection & Archive Update
    box(ax, 0.335, 0.210, 0.295, 0.160,
        "5. c-LFBO Candidate Selection",
        "$\\mathbf{x}_{t+1} = \\arg\\max_{\\mathbf{x} \\in \\mathcal{C}_t}\\, \\alpha_{\\mathrm{c\\text{-}LFBO}}(\\mathbf{x}; \\hat{\\mathbf{z}})$\nZero free geometric pre-filtering on pool\nDirect evaluation of selected candidate",
        "#ECFDF5", "#00A651", "#065F46", lw=1.9)

    box(ax, 0.675, 0.210, 0.295, 0.160,
        "6. Archive & Trust-Region Update",
        "Append $(\\mathbf{x}_{t+1},\\, y_{t+1},\\, c_{t+1})$ to $\\mathcal{D}_t$\nUpdate incumbent $\\mathbf{x}_{\\mathrm{best}}$ (100% feasible only)\nUpdate TR length $L$ & stagnation counter",
        "#FFFFFF", "#4B5563", "#1F2937")

    # Row 4 (y=0.050..0.125): Deliverable Banner
    box(ax, 0.335, 0.050, 0.635, 0.075,
        "Final Deliverables: Optimal Geometry + 100% Watertight 2-Manifold CFD STL Mesh",
        "", "#DCFCE7", "#15803D", "#14532D", lw=1.6, title_fs=8.6)

    # --- Clean non-crossing arrows routed strictly through gutters ---
    # Stage 1 -> Box 1
    arrow(ax, 0.266, 0.658, 0.335, 0.830, color="#2563EB", label="Frozen\n$\\phi(\\mathbf{x})$", lx=0.298, ly=0.775, lfs=7.3)
    # Box 1 -> Box 2 (utility u_GB feeds c-LFBO)
    arrow(ax, 0.630, 0.832, 0.675, 0.832, color="#059669")
    # Box 2 -> Box 5 routed cleanly down the central gutter x = 0.652!
    ax.plot([0.822, 0.822, 0.652, 0.652], [0.735, 0.703, 0.703, 0.398], color="#0D9488", lw=1.5, zorder=5)
    arrow(ax, 0.652, 0.398, 0.560, 0.370, color="#0D9488", label="$\\alpha_{\\mathrm{c\\text{-}LFBO}}$", lx=0.618, ly=0.413, lfs=7.5)
    # Box 4 -> Box 3 (LLM tube + meta params)
    arrow(ax, 0.675, 0.560, 0.630, 0.560, color="#9333EA", label="30% Tube\n+ Meta", lx=0.652, ly=0.625, lfs=7.1)
    # Box 3 -> Box 5 (5,120 candidates)
    arrow(ax, 0.482, 0.455, 0.482, 0.370, color="#16A34A", label="5,120 Cands", lx=0.432, ly=0.413, lfs=7.4)

    # Evaluation loop: Box 5 -> Benchmarks (top path) and Benchmarks -> Box 6 (dedicated bottom gutter y=0.168)
    arrow(ax, 0.335, 0.295, 0.266, 0.295, color="#EA580C", label="$\\mathbf{x}_{t+1}$", lx=0.300, ly=0.322, lfs=7.7)
    ax.plot([0.266, 0.298, 0.298, 0.745], [0.088, 0.088, 0.168, 0.168], color="#EA580C", lw=1.5, zorder=5)
    arrow(ax, 0.745, 0.168, 0.745, 0.210, color="#EA580C", label="$(y_{t+1},\\, c_{t+1})$", lx=0.530, ly=0.168, lfs=7.6)

    # Box 6 -> Box 4 (State / Stagnation)
    arrow(ax, 0.822, 0.370, 0.822, 0.455, color="#9333EA", label="State / Stag", lx=0.878, ly=0.413, lfs=7.4)
    # Box 6 -> Box 1 & 2 via right gutter x = 0.980
    ax.plot([0.970, 0.981, 0.981], [0.290, 0.290, 0.832], color="#4B5563", lw=1.35, ls=":", zorder=5)
    arrow(ax, 0.981, 0.832, 0.970, 0.832, color="#4B5563", lw=1.35)
    # Box 6 -> Final Deliverables (right side x=0.865, zero crossing!)
    arrow(ax, 0.865, 0.210, 0.865, 0.125, color="#15803D", label="Best at NFE=300", lx=0.916, ly=0.168, lfs=7.0)

    plt.tight_layout(pad=0.15)
    out = "/home/msds/c250089/notebook/repos/Renewable-Energy/figures/fig0_colt_malibo_architecture"
    fig.savefig(f"{out}.pdf", bbox_inches="tight")
    fig.savefig(f"{out}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}.pdf and .png")


if __name__ == "__main__":
    main()
