import os
import html
import requests
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

APP_NAME = "VENTURELAB"
PUBCHEM = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"

st.set_page_config(page_title="VentureLab | Chemistry Explorer", page_icon="⚗️", layout="wide")

# ----------------------------- Theme -----------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
:root { --ink:#eaf3f2; --muted:#9bb4b0; --teal:#4dd6bd; --deep:#071b20; --panel:#102b31; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background: radial-gradient(ellipse at 15% 0%, #153b40 0%, #091f25 38%, #06171c 100%); color:var(--ink); }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; color:#f1fbf8 !important; }
p, label, li { color:#d4e3df; }
[data-testid="stSidebar"] { background:#0b2429; border-right:1px solid #21454a; }
[data-testid="stSidebar"] * { color:#dcebe7; }
div[data-testid="stMetric"] { background:#102d32; border:1px solid #28535a; padding:16px; border-radius:14px; }
div[data-testid="stMetric"] label { color:#9bbab4 !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] { color:#62e0c7 !important; }
.stButton>button { border-radius:10px; border:1px solid #4dd6bd; background:#123b3e; color:#eafffa; font-weight:600; }
.stButton>button:hover { background:#1a5554; border-color:#8cf3dc; color:white; }
.stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] { background:#102b31 !important; color:#effbf7 !important; border-color:#31575c !important; }
.card { background:linear-gradient(145deg,rgba(19,54,59,.96),rgba(10,34,40,.96)); border:1px solid #285158; border-radius:18px; padding:20px 22px; margin:8px 0 16px 0; }
.eyebrow { color:#61ddc5; text-transform:uppercase; letter-spacing:2px; font-size:11px; font-weight:700; }
.hero { padding:28px 4px 18px 4px; }
.hero h1 { font-size:48px; margin:4px 0; letter-spacing:-2px; }
.hero p { color:#a9c2bd; font-size:16px; max-width:760px; }
.badge { display:inline-block; padding:5px 10px; border-radius:20px; background:#17443f; color:#82f0d6; font-size:12px; margin:3px; }
.small { color:#9bb8b2; font-size:12px; }
.element { border:1px solid #315d5c; background:#12363a; border-radius:10px; padding:7px 3px; text-align:center; min-height:67px; }
.element b { color:#71e4cc; font-size:18px; display:block; }
.element span { color:#e6f2ee; font-size:10px; }
a { color:#67e4cb !important; }
hr { border-color:#25484d; }
</style>
""", unsafe_allow_html=True)

# -------------------------- Element reference -------------------------------
# Atomic masses are standard approximate values; bracketed values are representative
# mass numbers for elements without a standard atomic weight.
ELEMENTS_RAW = """
H Hydrogen 1.008;He Helium 4.0026;Li Lithium 6.94;Be Beryllium 9.0122;B Boron 10.81;C Carbon 12.011;N Nitrogen 14.007;O Oxygen 15.999;F Fluorine 18.998;Ne Neon 20.180
Na Sodium 22.990;Mg Magnesium 24.305;Al Aluminium 26.982;Si Silicon 28.085;P Phosphorus 30.974;S Sulfur 32.06;Cl Chlorine 35.45;Ar Argon 39.948;K Potassium 39.098;Ca Calcium 40.078
Sc Scandium 44.956;Ti Titanium 47.867;V Vanadium 50.942;Cr Chromium 51.996;Mn Manganese 54.938;Fe Iron 55.845;Co Cobalt 58.933;Ni Nickel 58.693;Cu Copper 63.546;Zn Zinc 65.38
Ga Gallium 69.723;Ge Germanium 72.630;As Arsenic 74.922;Se Selenium 78.971;Br Bromine 79.904;Kr Krypton 83.798;Rb Rubidium 85.468;Sr Strontium 87.62;Y Yttrium 88.906;Zr Zirconium 91.224
Nb Niobium 92.906;Mo Molybdenum 95.95;Tc Technetium 98;Ru Ruthenium 101.07;Rh Rhodium 102.91;Pd Palladium 106.42;Ag Silver 107.87;Cd Cadmium 112.41;In Indium 114.82;Sn Tin 118.71
Sb Antimony 121.76;Te Tellurium 127.60;I Iodine 126.90;Xe Xenon 131.29;Cs Caesium 132.91;Ba Barium 137.33;La Lanthanum 138.91;Ce Cerium 140.12;Pr Praseodymium 140.91;Nd Neodymium 144.24
Pm Promethium 145;Sm Samarium 150.36;Eu Europium 151.96;Gd Gadolinium 157.25;Tb Terbium 158.93;Dy Dysprosium 162.50;Ho Holmium 164.93;Er Erbium 167.26;Tm Thulium 168.93;Yb Ytterbium 173.05
Lu Lutetium 174.97;Hf Hafnium 178.49;Ta Tantalum 180.95;W Tungsten 183.84;Re Rhenium 186.21;Os Osmium 190.23;Ir Iridium 192.22;Pt Platinum 195.08;Au Gold 196.97;Hg Mercury 200.59
Tl Thallium 204.38;Pb Lead 207.2;Bi Bismuth 208.98;Po Polonium 209;At Astatine 210;Rn Radon 222;Fr Francium 223;Ra Radium 226;Ac Actinium 227;Th Thorium 232.04
Pa Protactinium 231.04;U Uranium 238.03;Np Neptunium 237;Pu Plutonium 244;Am Americium 243;Cm Curium 247;Bk Berkelium 247;Cf Californium 251;Es Einsteinium 252;Fm Fermium 257
Md Mendelevium 258;No Nobelium 259;Lr Lawrencium 266;Rf Rutherfordium 267;Db Dubnium 268;Sg Seaborgium 269;Bh Bohrium 270;Hs Hassium 277;Mt Meitnerium 278;Ds Darmstadtium 281
Rg Roentgenium 282;Cn Copernicium 285;Nh Nihonium 286;Fl Flerovium 289;Mc Moscovium 290;Lv Livermorium 293;Ts Tennessine 294;Og Oganesson 294
"""
ELEMENTS = []
for row in ELEMENTS_RAW.replace("\n", "").split(";"):
    bits = row.strip().split()
    if len(bits) >= 3:
        ELEMENTS.append({"symbol":bits[0], "name":" ".join(bits[1:-1]), "mass":bits[-1]})
for i, el in enumerate(ELEMENTS, 1):
    el["number"] = i

def get_json(url, timeout=18):
    r = requests.get(url, timeout=timeout, headers={"User-Agent":"VentureLab/1.0 educational chemistry explorer"})
    r.raise_for_status()
    return r.json()

def pubchem_search(query):
    data = get_json(f"{PUBCHEM}/compound/name/{requests.utils.quote(query)}/cids/JSON")
    cids = data.get("IdentifierList", {}).get("CID", [])
    if not cids:
        raise ValueError("No matching compound was found in PubChem.")
    return cids[0]

def get_compound(cid):
    props = "MolecularFormula,MolecularWeight,IUPACName,CanonicalSMILES,IsomericSMILES,InChIKey,XLogP,ExactMass,HBondDonorCount,HBondAcceptorCount,RotatableBondCount, TPSA"
    props = props.replace(" ", "")
    data = get_json(f"{PUBCHEM}/compound/cid/{cid}/property/{props}/JSON")
    p = data["PropertyTable"]["Properties"][0]
    try:
        desc_data = get_json(f"{PUBCHEM}/compound/cid/{cid}/description/JSON")
        descriptions = desc_data.get("InformationList", {}).get("Information", [])
        desc = next((x.get("Description") for x in descriptions if x.get("Description")), "Description not available from this record.")
    except Exception:
        desc = "Description not available from this record."
    return p, desc

def show_3d(cid):
    sdf_url = f"{PUBCHEM}/compound/cid/{cid}/record/SDF?record_type=3d"
    viewer = f"""
    <div id="molview" style="width:100%;height:390px;position:relative;border-radius:14px;overflow:hidden;background:#f4f8f7;"></div>
    <script src="https://3Dmol.org/build/3Dmol-min.js"></script>
    <script>
    const el = document.getElementById('molview');
    const viewer = $3Dmol.createViewer(el, {{backgroundColor:'#f4f8f7'}});
    fetch('{sdf_url}').then(r => {{if(!r.ok) throw new Error('3D conformer unavailable'); return r.text();}})
    .then(sdf => {{viewer.addModel(sdf,'sdf'); viewer.setStyle({{}},{{stick:{{radius:0.18}},sphere:{{scale:0.25}}}}); viewer.zoomTo(); viewer.render(); viewer.spin(true);}})
    .catch(err => {{el.innerHTML='<div style="padding:24px;color:#244">A 3D conformer is not available for this record. Try the 2D structure or another compound.</div>'; }});
    </script>
    """
    components.html(viewer, height=405, scrolling=False)

def search_and_display(query):
    with st.spinner("Searching PubChem and retrieving compound data…"):
        cid = pubchem_search(query)
        p, desc = get_compound(cid)
    st.session_state["active_compound"] = {"cid":cid, "props":p, "description":desc, "query":query}
    return st.session_state["active_compound"]

def ai_answer(question, compound):
    try:
        key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", ""))
    except Exception:
        key = os.getenv("GEMINI_API_KEY", "")
    if not key:
        return ("The AI assistant is not connected yet. Add a Gemini API key as GEMINI_API_KEY in "
                ".streamlit/secrets.toml or your deployment secrets. I can still show verified "
                "PubChem data for this compound above.")
    prompt = f"""You are VentureLab's educational chemistry assistant. Explain clearly for an undergraduate student.
Compound data: {json.dumps(compound, default=str)}
Question: {question}
Give scientifically careful educational information. Distinguish known facts from uncertainty. Do not provide instructions for making, extracting, misusing, or obtaining hazardous substances or drugs."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
    body = {"contents":[{"parts":[{"text":prompt}]}]}
    try:
        data = requests.post(url, json=body, timeout=30).json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return "I couldn't reach the AI service. Check the API key and try again."

# ------------------------------ Sidebar --------------------------------------
with st.sidebar:
    st.markdown("## ⚗️ VENTURELAB")
    st.caption("Chemistry, made explorable.")
    page = st.radio("NAVIGATION", ["Compound Explorer", "Periodic Table", "Chemistry Quiz", "About VentureLab"])
    st.markdown("---")
    st.markdown("**DATA SOURCES**")
    st.caption("PubChem PUG REST · Periodic table reference data")
    st.caption("Internet access is required for live compound lookups and 3D models.")
    st.markdown("---")
    st.markdown('<div class="small">Developed by<br><b>Vidhyalashmi S</b><br>B.Tech CSE (AI&ML)<br>SRM Institute of Science and Technology</div>', unsafe_allow_html=True)

# ------------------------------ Header ---------------------------------------
st.markdown("""
<div class="hero">
 <div class="eyebrow">An interactive chemistry discovery platform</div>
 <h1>Explore the <span style="color:#5be0c6">building blocks</span><br>of everything.</h1>
 <p>Search chemical compounds, elements, biomolecules and medicines. Explore molecular structures, properties, notation and real-world applications — all in one place.</p>
 <span class="badge">118 elements</span><span class="badge">PubChem-powered search</span><span class="badge">Interactive 3D</span><span class="badge">Learn by exploring</span>
</div>
""", unsafe_allow_html=True)

if page == "Compound Explorer":
    st.markdown("### 🔎 Compound & molecule explorer")
    st.write("Search by a common name, chemical name, formula, or a PubChem-recognised synonym.")
    c1, c2 = st.columns([5,1])
    with c1:
        query = st.text_input("Search chemistry", placeholder="Try caffeine, glucose, ethanol, aspirin, water…", label_visibility="collapsed")
    with c2:
        do_search = st.button("Explore →", use_container_width=True)
    if do_search and query.strip():
        try:
            search_and_display(query.strip())
        except requests.exceptions.RequestException:
            st.error("Could not connect to PubChem. Check your internet connection and try again.")
        except Exception as e:
            st.warning(str(e))
    if not st.session_state.get("active_compound"):
        st.markdown('<div class="card"><div class="eyebrow">Start exploring</div><h3>Popular starting points</h3><p>Choose a sample to load its chemistry profile.</p></div>', unsafe_allow_html=True)
        cols = st.columns(5)
        for col, name in zip(cols, ["Caffeine", "Glucose", "Ethanol", "Aspirin", "Water"]):
            with col:
                if st.button(name, use_container_width=True):
                    try:
                        search_and_display(name)
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
    compound = st.session_state.get("active_compound")
    if compound:
        p = compound["props"]; cid = compound["cid"]
        st.markdown(f"## {html.escape(str(p.get('IUPACName') or compound['query']))}")
        st.markdown(f'<span class="badge">PubChem CID {cid}</span><span class="badge">{html.escape(str(p.get("MolecularFormula","Formula unavailable")))}</span>', unsafe_allow_html=True)
        metrics = st.columns(4)
        metrics[0].metric("Molecular mass", f"{p.get('MolecularWeight','—')} g/mol")
        metrics[1].metric("Exact mass", f"{p.get('ExactMass','—')} Da")
        metrics[2].metric("H-bond donors", p.get("HBondDonorCount","—"))
        metrics[3].metric("H-bond acceptors", p.get("HBondAcceptorCount","—"))
        tabs = st.tabs(["Overview", "3D structure", "Chemical properties", "AI chemistry assistant"])
        with tabs[0]:
            left, right = st.columns([1,1])
            with left:
                st.markdown("### About this compound")
                st.write(compound["description"])
                st.markdown("**Canonical SMILES**")
                st.code(p.get("CanonicalSMILES", "Not available"), language="text")
                st.markdown("**Isomeric SMILES**")
                st.code(p.get("IsomericSMILES", "Not available"), language="text")
                st.markdown("**InChIKey**")
                st.code(p.get("InChIKey", "Not available"), language="text")
            with right:
                st.markdown("### 2D structure")
                st.image(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/PNG", caption="2D structure image supplied by PubChem", use_container_width=True)
            st.markdown(f"[Open this record on PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/{cid})")
        with tabs[1]:
            st.markdown("### Rotate and inspect the molecule")
            st.caption("Drag to rotate · scroll to zoom · the model spins automatically.")
            show_3d(cid)
            st.caption("3D conformer availability depends on the PubChem record.")
        with tabs[2]:
            st.markdown("### Computed chemical descriptors")
            descriptors = {
                "Molecular formula":p.get("MolecularFormula"), "Molecular weight (g/mol)":p.get("MolecularWeight"),
                "Exact mass (Da)":p.get("ExactMass"), "XLogP (computed)":p.get("XLogP"),
                "Topological polar surface area (Å²)":p.get("TPSA"), "Hydrogen-bond donors":p.get("HBondDonorCount"),
                "Hydrogen-bond acceptors":p.get("HBondAcceptorCount"), "Rotatable bonds":p.get("RotatableBondCount"),
                "Canonical SMILES":p.get("CanonicalSMILES"), "Isomeric SMILES":p.get("IsomericSMILES")
            }
            st.dataframe(pd.DataFrame([{"Property":k,"Value":v if v is not None else "Not reported"} for k,v in descriptors.items()]), hide_index=True, use_container_width=True)
            st.info("Bond lengths, angles and bond-order details are structure-dependent. Use the interactive 3D viewer for spatial inspection; not every descriptor is available for every PubChem record.")
        with tabs[3]:
            st.markdown("### Ask the VentureLab assistant")
            st.caption("Ask about bonding, functional groups, polarity, biological role, safety context or industrial applications.")
            question = st.text_area("Your question", placeholder="Why is this molecule polar? What are its common industrial applications?", height=90)
            if st.button("Ask assistant"):
                if question.strip():
                    with st.spinner("Preparing an explanation…"):
                        st.markdown(ai_answer(question, {"cid":cid,"properties":p,"description":compound["description"]}))
                else:
                    st.info("Type a question first.")

elif page == "Periodic Table":
    st.markdown("### 🧪 Interactive periodic table")
    st.write("Select any of the 118 elements to view its reference information.")
    chosen = st.selectbox("Choose an element", [f'{e["number"]}. {e["symbol"]} — {e["name"]}' for e in ELEMENTS])
    n = int(chosen.split(".")[0]); el = ELEMENTS[n-1]
    a,b,c = st.columns(3)
    a.metric("Atomic number", el["number"])
    b.metric("Symbol", el["symbol"])
    c.metric("Standard atomic mass", el["mass"])
    st.markdown(f'<div class="card"><div class="eyebrow">Element profile</div><h2 style="font-size:36px">{el["symbol"]} · {el["name"]}</h2><p>Element {el["number"]} in the periodic table.</p><p><b>Atomic number:</b> {el["number"]}<br><b>Approximate atomic mass:</b> {el["mass"]} u<br><b>Element name:</b> {el["name"]}</p></div>', unsafe_allow_html=True)
    st.info("This built-in reference covers all 118 officially recognised elements. For detailed physical constants, isotopes, electron configurations and current specialist data, consult the linked authoritative element databases below.")
    st.markdown("**Further element references**")
    st.markdown("- [Royal Society of Chemistry — Periodic Table](https://www.rsc.org/periodic-table)")
    st.markdown("- [NIST — Atomic Spectra Database](https://physics.nist.gov/asd)")
    st.markdown("- [PubChem Periodic Table](https://pubchem.ncbi.nlm.nih.gov/periodic-table/)")
    st.markdown("**Browse all 118 elements**")
    grid = st.columns(10)
    for idx, e in enumerate(ELEMENTS):
        with grid[idx % 10]:
            st.markdown(f'<div class="element"><b>{e["symbol"]}</b><span>{e["number"]}<br>{e["name"]}</span></div>', unsafe_allow_html=True)

elif page == "Chemistry Quiz":
    st.markdown("### 🎯 Chemistry knowledge check")
    st.write("A quick interactive quiz to reinforce chemistry concepts.")
    questions = [
        ("What does the SMILES notation represent?", ["A molecule's linear text representation", "Its boiling point", "Its atomic number", "Its colour"], 0, "SMILES encodes molecular structure as a text string."),
        ("What is the molecular formula of water?", ["CO₂", "H₂O", "H₂O₂", "HO"], 1, "A water molecule contains two hydrogen atoms and one oxygen atom."),
        ("Which particle determines an element's atomic number?", ["Neutron", "Electron", "Proton", "Molecule"], 2, "The atomic number equals the number of protons in the nucleus."),
        ("Which type of bond involves sharing electron pairs?", ["Ionic", "Covalent", "Metallic only", "Hydrogen bond"], 1, "Covalent bonds form when atoms share electron pairs."),
        ("Which database powers VentureLab's compound lookup?", ["PubChem", "Weather API", "OpenStreetMap", "GitHub"], 0, "VentureLab retrieves compound records from PubChem.")
    ]
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    for i,(q,opts,correct,explain) in enumerate(questions):
        st.markdown(f'<div class="card"><b>Question {i+1} of {len(questions)}</b><p>{q}</p></div>', unsafe_allow_html=True)
        st.session_state.quiz_answers[i] = st.radio(f"Choose an answer for question {i+1}", opts, key=f"quiz_{i}", label_visibility="collapsed")
    if st.button("Check my answers"):
        score = sum(1 for i,(_,opts,correct,_) in enumerate(questions) if opts.index(st.session_state.quiz_answers[i]) == correct)
        st.success(f"You scored {score} / {len(questions)}")
        for i,(q,opts,correct,explain) in enumerate(questions):
            picked = opts.index(st.session_state.quiz_answers[i])
            st.write(f"**{i+1}. {'Correct' if picked == correct else 'Review'}** — {explain}")

else:
    st.markdown("### About VentureLab")
    st.markdown("""
    <div class="card">
      <div class="eyebrow">Project vision</div>
      <h2>Make chemistry easier to explore.</h2>
      <p>VentureLab is an educational chemistry discovery platform designed to bring compound search, molecular structures, chemical descriptors, element reference data and interactive learning into one clean interface.</p>
      <p><b>Developed by</b><br>Vidhyalashmi S<br>B.Tech CSE (AI&ML)<br>SRM Institute of Science and Technology</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("**Technology stack**")
    st.write("Python · Streamlit · PubChem PUG REST API · 3Dmol.js · Pandas")
    st.markdown("**Data and scope**")
    st.write("Compound search connects to PubChem, a large public chemical information resource. It covers a very broad collection of substances, but no single database contains literally every chemical substance in existence. Data availability and completeness vary by compound.")
    st.markdown("**Responsible use**")
    st.write("VentureLab is for education and information. Database records may be incomplete or updated over time. Do not use the app as a substitute for laboratory procedures, medical advice, regulatory guidance or a formal safety data sheet.")
    st.markdown("- [PubChem](https://pubchem.ncbi.nlm.nih.gov/)")
    st.markdown("- [PubChem PUG REST documentation](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest)")
    st.markdown("- [3Dmol.js](https://3dmol.org/)")
