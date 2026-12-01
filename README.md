# *Renewable Energy* 期刊投稿论文：CoLT-MALIBO

**英文题目**：*CoLT-MALIBO: Constrained LLM-Guided Trust-Region Likelihood-Free Bayesian Meta-Learning for High-Dimensional Airfoil and Tidal Turbine Blade Shape Optimization*

**目标期刊**：*Renewable Energy*（Elsevier，`elsarticle` 官方模板，编号引用样式 `elsarticle-num`）

**作者**：Ximing Huang$^a$, Xiuqing Xing$^{b,*}$, Xiaoqin Zhang$^b$, Chang Wei Kang$^b$
- $^a$ College of Computing and Data Science, Nanyang Technological University, Singapore
- $^b$ Institute of Advanced Intelligence and Computing, Agency for Science, Technology and Research (A*STAR), Singapore

---

## 仓库目录结构

```text
Renewable-Energy/
├── main.tex                                      # Elsevier Renewable Energy 完整 LaTeX 手稿
├── main.pdf                                      # 已编译 23 页出版级 PDF（零正文/表格 Overfull）
├── references.bib                                # 32 篇核验 BibTeX 参考文献库
├── scripts/
│   └── make_arch_fig.py                          # Fig. 1 CoLT-MALIBO 架构矢量图生成脚本
└── figures/
    ├── fig0_colt_malibo_architecture.pdf         # Fig. 1: 离线零泄漏元训练 + 在线双信任域/LLM 闭环架构
    ├── fig1_2d_main_combined.pdf                 # Fig. 2: 2D Boeing 737B 主对比（收敛曲线 + 分布）
    ├── fig3_2d_ablation_combined.pdf             # Fig. 3: 2D Boeing 737B 单组件消融实验
    ├── fig5_2d_airfoil_shapes.pdf                # Fig. 4: 2D 中位数最优翼型几何轮廓对比
    ├── fig2_3d_main_convergence_dual.pdf         # Fig. 5: 3D Bahaj (2007) 主对比（全预算 1–300 + 前 100 步缩放）
    ├── fig4_3d_ablation_convergence_dual.pdf     # Fig. 6: 3D Bahaj (2007) 单组件消融（全预算 1–300 + 前 100 步缩放）
    ├── fig6_3d_blade_aero_combined.pdf           # Fig. 7: 3D 展向弦长/扭角/攻角与 Root/Mid/Tip 三站位水翼截面
    └── (含各独立单图矢量 PDF 备份)
```

---

## 本地编译方式

```bash
# 推荐：使用 Tectonic 一键自动编译（含 BibTeX）
tectonic main.tex

# 或使用标准 TeX Live 工具链
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

> 配套全部 10 个 100% 水密 2-Manifold CFD 验证用 STL 模型（2D Boeing 737B 5 个 + 3D Bahaj 2007 5 个）与完整可复现实验代码均托管于 `MALIBO-upgrade` 仓库。
