# FarmLedger — Decentralized Land Registration for AI-Driven Agriculture

FarmLedger is an academic prototype for a land-registration workflow. The original project materials explore Django, Ethereum smart contracts, IPFS file storage and machine-learning-based fraud detection.

## What works in this organized local demo

- Buyer and seller registration/login (passwords are hashed in the local database).
- Buyer file submission with a SHA-256 integrity fingerprint.
- Seller review with accept/reject decisions.
- Buyer request-status view.
- Django admin for local demo records.
- Original Solidity contract, compiled contract artifact, dataset, notebooks, frontend assets and project reports are retained.

## Important scope note

This package has a **runnable local demonstration workflow**, not a fully restored version of every original integration. The uploaded archives did not include the trained model artifacts `model/selected.npy`, `model/data.npy` or `model/cnn_weights.hdf5`. The original code also expects a local Ethereum JSON-RPC node and IPFS API. Those services and model files cannot be recreated reliably from source code alone.

Therefore, the current demo stores user/request records in SQLite and uploaded files locally. It computes a SHA-256 fingerprint, but does **not** claim that a file was uploaded to IPFS, written to Ethereum, or scored by the trained AI model. The original contract and notebooks are preserved for future integration.

## Quick start — Windows

1. Install Python 3.10 or 3.11 from the official Python website and enable **Add Python to PATH**.
2. Extract this ZIP.
3. Double-click `run_windows.bat`. The script creates a virtual environment, installs dependencies, applies database migrations and starts Django.
4. Open `http://127.0.0.1:8000/` in your browser.
5. Register one Buyer account and one Seller account in separate browser sessions (or log out between accounts).

If Windows blocks the script, open PowerShell in this folder and run:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Project structure

```text
FarmLedger_Professional/
├── Land/                    # Django project settings and URL routing
├── LandApp/                 # Demo workflows, models, templates and static assets
├── Dataset/                 # Original transaction dataset
├── contracts/               # Original Solidity source and compiled JSON
├── notebooks/               # Original ML notebooks and exported HTML
├── docs/original_materials/ # Reports, presentations and preserved source files
├── manage.py
├── requirements.txt
├── run_windows.bat
└── README.md
```

## Deployment notes

`Procfile` and `render.yaml` provide a starting point for a Django web-service deployment. Before making a public deployment, configure a persistent PostgreSQL database and persistent/private file storage; the included SQLite database and local media folder are intended for local testing and are not durable on many free hosting plans. Set a strong `DJANGO_SECRET_KEY`, configure allowed hosts, and review Django's deployment checklist. A public web URL for this demo is not created until you deploy it to a hosting account.

## Security and academic-use warning

The original Solidity contract stores passwords in plaintext and permits unrestricted writes. It is retained as an academic artifact, not a production-safe land registry. Do not deploy it with real personal information or real funds. The local demo uses Django password hashing, but it is still a demonstration and needs a full security review before real-world use.
