# CoLT-MALIBO — *Renewable Energy* 期刊投稿手稿仓库

本仓库存放针对 **Elsevier *Renewable Energy*** 期刊撰写的完整英文投稿手稿及其配套矢量图、参考文献库与编译成品。论文提出 **CoLT-MALIBO**（**Co**nstrained **L**LM-guided **T**rust-region **MALIBO**），在两个严格零泄漏的高维强约束气动基准上系统验证算法性能：

1. **2D Boeing 737B 强约束民机翼型（$D=18$）**：$Re = 5.5\times 10^6, \alpha = 2.0^\circ$，10 项工业几何与俯仰力矩约束（$C_M \ge -0.15$），离线先验仅在 5 个非 B737B 的 NACA 翼型（250 项任务）上零泄漏重训；`CoLT-MALIBO` 均值达 **$225.74 \pm 14.19$**（中位数 $230.61$，峰值 $241.91$，$105$ 步达 $L/D=200$，较 `LLM-Meta-TuRBO` 提速 **$2.49\times$**），在全部 7 种方法中全面第一。
2. **3D Perturbed DTU 10 MW 海上参考风力机叶片（$D=63$）**：严格对齐 **Madsen et al. (2019, *Wind Energy Science*, 4, 163–192)** / IEA Wind Task 37 退化基准（$R = 89.166\,\text{m}$，$V_\infty = 8.0\,\text{m/s}$，$6.69\,\text{rpm}$ / $\text{TSR} = 7.81$，$0^\circ$ 变桨，全湍流 `FFA-W3` 族，双结构载荷上限 $T \le 1.25\,T_0 = 649.1\,\text{kN}$ 且 $M_{\text{bend}} \le 1.20\,M_0 = 12{,}109.7\,\text{kN}\cdot\text{m}$，均严格低于原版 DTU 10 MW 载荷 $15\%\text{--}18\%$），离线先验在 100 项排除测试风速/TSR/桨距角的海上风电工况上零泄漏重训；`CoLT-MALIBO` 将原版 `MALIBO` 从 $0.1\%$ 在线可行率（$+1.49\%$）拉升至 **$3391.4 \pm 16.8\,\text{kW}$**（均值 **$+13.26\%$**，中位数 $3394.7\,\text{kW}$，峰值 **$3412.7\,\text{kW}$ / $+13.97\%$**，$C_p = 0.4357$），在全部 7 种方法中全面第一，较 `TuRBO-1` 提升 $+27.7\,\text{kW}$（$p_w = 0.0059$）、较 `LLM-Meta-TuRBO` 提升 $+24.0\,\text{kW}$（$8/10$ 胜且标准差降低 $42\%$）、较 `w/o LLM` 提升 $+32.4\,\text{kW}$（$p_t = 0.0077$），并保持质量近乎中性（体积变化 $-0.69\%$）。

## 仓库目录结构

```text
Renewable-Energy/
├── main.tex                          # Elsevier elsarticle (preprint,3p,11pt) 完整投稿源码
├── main.pdf                          # Tectonic 编译成品 PDF
├── references.bib                    # 34 篇逐条核验的同行评审参考文献（含 Madsen 2019、Bak 2013 与 Xing & Damodaran AIAA-2002-5643）
├── scripts/
│   └── make_arch_fig.py              # Fig. 1 CoLT-MALIBO 端到端矢量架构图生成脚本
├── figures/
│   ├── fig0_colt_malibo_architecture.{pdf,png}  # Fig. 1 方法架构图
│   ├── fig1_2d_main_combined.pdf                # Fig. 2 (2D Group 1 主对比收敛 + 箱线图)
│   ├── fig3_2d_ablation_combined.pdf            # Fig. 3 (2D Group 2 单组件消融收敛 + 箱线图)
│   ├── fig5_2d_airfoil_shapes.pdf               # Fig. 4 (2D 中位数代表性最优翼型轮廓)
│   ├── fig2_3d_main_convergence_dual.pdf        # Fig. 5 (3D Group 1 主对比全预算 + NFE 1–100 缩放双联图)
│   ├── fig4_3d_ablation_convergence_dual.pdf    # Fig. 6 (3D Group 2 消融全预算 + NFE 1–100 缩放双联图)
│   └── fig6_3d_blade_aero_combined.pdf          # Fig. 7 (3D 展向气动分布 + Root/Mid/Tip 三站位截面图)
└── README.md                         # 本说明文档
```

## 编译命令

使用环境内置的 `tectonic` 一键编译（自动调用 BibTeX 并解析 `elsarticle` / `elsarticle-num`）：

```bash
/home/msds/c250089/miniforge3/envs/latex_env/bin/tectonic main.tex
```

## 配套实验代码与水密 CFD STL

完整的零泄漏重训脚本、10 种子评测数据及全部 10 个 100% 水密闭合 2-Manifold STL 几何文件（5 个 2D Boeing 737B 翼型 + 5 个 3D Perturbed DTU 10 MW 海上风电叶片）位于相邻仓库 `../MALIBO-upgrade/`。
