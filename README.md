# VentureLab — Interactive Chemistry Explorer

**Developed by:** Vidhyalashmi S  
**Program:** B.Tech CSE (AI&ML)  
**Institution:** SRM Institute of Science and Technology

VentureLab is a Streamlit educational app for exploring chemical compounds, elements, molecular structures, chemical descriptors and chemistry concepts.

## Features
- Live compound lookup using the PubChem PUG REST API
- Compound overview, molecular formula, molecular mass, SMILES and InChIKey
- 2D structure images and interactive 3D molecular viewer (3Dmol.js)
- Chemical descriptor table (when available in PubChem)
- Built-in reference for all 118 recognised elements
- Chemistry quiz
- Optional AI chemistry assistant powered by Google Gemini

## Run locally
1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

## Enable the AI assistant (optional)
Create `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```
Do not commit `secrets.toml` to GitHub. It is ignored by `.gitignore`.

For Streamlit Community Cloud, open your app's **Settings → Secrets** and add the same key there. Without a key, compound lookup and the rest of the app still work; the assistant will explain how to connect it.

## Deploy on Streamlit Community Cloud
1. Push this project to a GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Choose **Create app**, select the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy.

## Data coverage and limitations
PubChem is a large public chemical information resource and supports broad searches across compounds, drugs, biomolecules and other substances. It is not literally an exhaustive catalogue of every substance ever described. Search results and available properties depend on PubChem's records and internet connectivity.

The periodic table panel includes all 118 officially recognised elements with atomic number, symbol, name and approximate atomic mass. For detailed element data, it links to RSC, NIST and PubChem references.

3D conformers and some computed properties are not available for every record. Bond lengths, angles and functional-group annotations are not guaranteed for every compound. Always verify important scientific, safety, medical or regulatory information using authoritative specialist sources.

## Sources / technologies
- PubChem PUG REST: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- Royal Society of Chemistry Periodic Table: https://www.rsc.org/periodic-table
- NIST Atomic Spectra Database: https://physics.nist.gov/asd
- 3Dmol.js: https://3dmol.org/
- Streamlit: https://streamlit.io/

## License
For educational use. Review the terms and attribution requirements of external data and services before public/commercial redistribution.
