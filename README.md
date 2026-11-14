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
