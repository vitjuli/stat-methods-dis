# S1: Statistical Methods for Data-Intensive Science (Cambridge, 2025)

This repository contains code, exercises, and coursework materials for the **S1: Statistical Methods for Data-Intensive Science** module at the University of Cambridge.

---

## 🧠 Repository Overview

```
.
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── environment.yml
├── pyproject.toml
│
├── src/stat_methods_dis/
│   ├── datasets.py
│   └── utils/
│       └── plotting.py
│
├── notebooks/
│   └── task_01_exploration.ipynb
│
├── tasks/
│   ├── task_01/
│   ├── task_02/
│   └── task_03/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/figures/
│
├── tests/
│
└── coursework/
    ├── project/      # code modules or scripts
    ├── report/       # latex/pdf report files
    ├── data/         # cleaned or aggregated data
    └── notebooks/    # analysis notebooks
```

---

## 🚀 Quickstart

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run JupyterLab
jupyter lab
```

---

## 💡 Workflow Guidelines

| Step | Action | Folder |
|------|---------|---------|
| 1 | Read task description | `tasks/task_01/problem.md` |
| 2 | Explore data and methods | `notebooks/task_01_exploration.ipynb` |
| 3 | Implement clean functions | `tasks/task_01/solution.py` |
| 4 | Write the report notebook | `tasks/task_01/solution.ipynb` |
| 5 | Store plots | `reports/figures/` |
| 6 | Prepare final coursework | `coursework/` |

---

## 🧩 Coursework

The `coursework/` directory is structured for the final project submission.  
Include:
- Data preprocessing and analysis scripts under `/project`.
- Jupyter notebooks for exploration under `/notebooks`.
- Final written report under `/report`.
- Cleaned or derived data under `/data`.

---

## 📜 License

MIT License (© 2025 Iuliia Vitiugova)
