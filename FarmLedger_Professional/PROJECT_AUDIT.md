# FarmLedger source review and changes

## Inputs reviewed
- Main project archive: dataset, Solidity source/compiled artifact, notebooks, reports and helper scripts.
- `Land(1).zip`: Django project configuration.
- `LandApp(1).zip`: Django app, templates, static assets and original views.

## Problems in the supplied source
- The three archives split the project across separate ZIPs.
- The original `LandApp/views.py` connects to Ganache and IPFS and loads model files at Python import time; the server can fail before a page loads if those services are unavailable.
- Required model files `model/selected.npy`, `model/data.npy` and `model/cnn_weights.hdf5` were absent from all supplied archives.
- The source expects a local Ethereum node at `127.0.0.1:9545` and IPFS at `127.0.0.1:5001`.
- The original source stores user passwords in plaintext in its Solidity contract.
- Original dependency notes contain shell commands rather than a standard pip requirements file and include legacy TensorFlow/Keras versions.

## Changes in this package
- Combined the split Django project and app into one consistent folder structure.
- Preserved the original views source as `docs/original_materials/views_original.py`.
- Replaced startup-time external-service calls with an explicit local demo workflow so Django can start without Ganache, IPFS or unavailable ML artifacts.
- Added local Django models, migrations, hashed passwords, buyer/seller sessions, file upload hashing and seller decisions.
- Added a modern Django dependency list, Windows launcher, deployment starter files and setup documentation.
- Preserved the supplied Solidity files, notebooks, dataset, templates/static assets, reports and presentations.

## Verification boundary
Python source files pass bytecode compilation in the build environment. Django itself could not be installed in this build environment because package-network access is unavailable, so a live Django server test was not possible here. Run the included Windows launcher on a machine with Python and internet access to install Django and perform the runtime test.

## Not claimed as completed
- Original trained AI model inference (model artifacts are missing).
- Real IPFS uploads.
- Real Ethereum transactions or contract deployment.
- A public hosted live URL.
