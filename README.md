# Inventory Intelligence Copilot

Inventory Intelligence Copilot is a small prototype for eCommerce inventory and demand-planning analysis.

It combines structured sales, inventory, and product data with a simple rules engine and a natural-language question interface.

## Features
- Stockout risk analysis
- Overstock detection
- Replenishment priority suggestions
- Natural-language summaries for common inventory questions

## Project structure
- `data/raw/` sample input files
- `data/processed/` generated outputs
- `src/` Python modules
- `app/streamlit_app.py` Streamlit UI
- `main.py` batch generation script

## Local setup
```bash
python -m venv .venv
```

### Windows PowerShell
```powershell
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Generate processed outputs:
```bash
python main.py
```

Run the app:
```bash
streamlit run app/streamlit_app.py
```

## Example questions
- Which SKUs are at highest stockout risk?
- Show overstock items
- What should I replenish first?
