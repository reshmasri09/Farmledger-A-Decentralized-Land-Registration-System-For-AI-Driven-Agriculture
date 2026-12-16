# 🌱 FarmLedger – A Decentralized Land Registration System for AI-Driven Agriculture

### Final Year Major Project | Blockchain | Artificial Intelligence | Django | Ethereum | IPFS

🚀 **Live Demo:** https://farmledger-ln4m.onrender.com/

FarmLedger is a decentralized land registration system designed to improve transparency, security, and trust in agricultural land management. The project explores blockchain technology, smart contracts, decentralized file storage, and machine learning to support secure land registration and fraud detection.

## 🎯 Project Objectives

- Develop a transparent land registration workflow.
- Maintain secure digital records of land-related transactions.
- Explore blockchain-based record management using Ethereum.
- Integrate decentralized document storage using IPFS.
- Explore AI-based techniques for detecting potentially fraudulent land transactions.

## ✨ Implemented Features

- Buyer and Seller Registration & Login.
- Secure password hashing.
- Land document submission.
- SHA-256 document integrity fingerprint generation.
- Seller request review and approval/rejection.
- Buyer request-status tracking.
- Django-based database management.
- Responsive frontend templates.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Django |
| Database | SQLite |
| Blockchain | Ethereum, Solidity |
| Smart Contracts | Solidity |
| Decentralized Storage | IPFS |
| Machine Learning | LightGBM, Scikit-learn |
| Development Tools | VS Code, Remix, Ganache |

## 🏗️ System Architecture

1. User Registration – Buyers and sellers register on the platform.
2. Land Request – Buyers submit land-related documents.
3. Document Integrity – SHA-256 generates a fingerprint for uploaded documents.
4. Seller Verification – Sellers review submitted requests.
5. Status Tracking – Buyers can monitor request decisions.

## 📂 Project Structure

```text
FarmLedger/
├── Land/
├── LandApp/
├── Dataset/
├── contracts/
├── notebooks/
├── docs/
├── manage.py
├── requirements.txt
└── README.md
```

## 🚀 Running the Project Locally

1. Install Python 3.10 or 3.11.
2. Extract the project.
3. Open the project folder in VS Code.
4. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

5. Install dependencies and run migrations:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

6. Open `http://127.0.0.1:8000/` in your browser.

## 🔬 Original Research & Development Components

The project also includes:

- Solidity smart contract source code.
- Compiled contract artifacts.
- Original transaction dataset.
- Machine learning notebooks.
- Project documentation and reports.

These components represent the broader project architecture and development work.

## ⚙️ Technical Implementation Notes

The currently tested Django workflow uses SQLite for records and local file storage for uploaded documents.

The original AI model artifacts and live Ethereum/IPFS service connections require additional restoration and integration. Therefore, actual AI prediction, Ethereum transactions, and IPFS uploads are not currently claimed as operational features.

## 🔐 Security Considerations

This project is an academic implementation and is not intended for production land registration. The original smart contract requires security improvements before real-world deployment.

## 👩‍💻 Project

**Project Name:** FarmLedger  
**Category:** Final Year Major Project  
**Domain:** Blockchain & Artificial Intelligence

**GitHub Repository:** https://github.com/reshmasri09/Farmledger-A-Decentralized-Land-Registration-System-For-AI-Driven-Agriculture

---

*Developed as a Final Year Major Project.*
