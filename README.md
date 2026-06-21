# SentinelAI – AI Border Intrusion Detection System

## Overview

SentinelAI is a multi-agent border surveillance and threat intelligence platform that detects unauthorized border activity using computer vision and AI.

The system combines object detection, threat assessment, intelligence retrieval, and automated mission reporting into a unified command dashboard.

---

## Features

* YOLOv8-based intrusion detection
* SAHI-enhanced small object detection
* Multi-Agent Architecture

  * Terrain Agent
  * Observation Agent
  * Threat Agent
  * Intelligence Agent
  * Fusion Agent
* ChromaDB-based intelligence retrieval
* RAG-powered threat context generation
* Ollama LLM integration
* Streamlit command dashboard
* Automated mission report generation

---

## Tech Stack

* Python
* YOLOv8
* SAHI
* Streamlit
* ChromaDB
* LangChain
* LangGraph
* Ollama

---

## Project Architecture

Image Input
↓
YOLOv8 + SAHI Detection
↓
Observation Agent
↓
Threat Agent
↓
Terrain Agent
↓
Intelligence Retrieval (RAG)
↓
Fusion Agent
↓
Mission Report

---

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Author

Disha Agrawal

