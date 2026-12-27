# Global-Cyber-Attack-Tracking
A curated dataset and tracking repository of publicly reported cyberattacks, data breaches, 
and nation-state cyber incidents from 2010 to the present.

## About This Repository
Because no single registry captures every cyber incident globally, this repository aggregates and standardizes verified records from 
major open-source intelligence (OSINT), academic, and regulatory trackers—including the Privacy Rights Clearinghouse, CSIS, Council on Foreign Relations (CFR), and EuRepoC.

## Repository Structure
* `data/cyberattacks.csv` — Standardized dataset of cyber incidents from 2010 to the present.
* `scripts/analyze.py` — Python script for basic summary statistics and incident breakdowns.

## What's Included in the Data
* **Incident Metadata:** Date, target organization, industry sector, and country.
* **Attack Classification:** Threat actor (where attributed), attack vector (e.g., ransomware, phishing, supply chain compromise), and motive.
* **Impact Metrics:** Estimated records compromised and reference source URLs.

## Data Limitations
This dataset only reflects **publicly disclosed** incidents. Unreported breaches, classified government operations, 
and incidents resolved privately without regulatory filing are not captured.
