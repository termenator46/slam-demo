# Warehouse SLAM Demo — QA Validation
[![Build](https://img.shields.io/github/actions/workflow/status/termenator46/slam-demo/ci.yml?branch=main)](https://github.com/termenator46/slam-demo/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11-blue)]()

Visual SLAM testing and route planning verification.

## Contents
- Data checks for SLAM outputs (poses, maps)
- Route planning sanity (graph connectivity, path length)
- Telemetry API smoke (placeholder)
- CI via GitHub Actions

## Quick start
```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest -q
```
