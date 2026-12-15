import json
import pathlib
import subprocess
import sys
import streamlit as st

st.set_page_config(page_title="BAND Dark Factory", layout="centered")
st.title("BAND Dark Factory")
st.caption("Starfield Labs - Dark Factory Hackathon | Python only, no API, no key")
st.markdown("Pipeline: **room.json -> dispatch.json -> build.json -> run_all.py**")

if st.button("Run full check - python run_all.py"):
    with st.spinner("Running..."):
        r = subprocess.run([sys.executable, "run_all.py"], text=True, capture_output=True)
        st.code(r.stdout + r.stderr)
        if r.returncode == 0:
            st.success("FINAL APPROVED - all stages passed")
        else:
            st.error("REJECT - see log above")

st.subheader("FINAL_REPORT.md")
report = pathlib.Path("FINAL_REPORT.md")
if report.exists():
    st.markdown(report.read_text(encoding="utf-8"))
else:
    st.info("FINAL_REPORT.md not found")

for name in ["room.json", "dispatch.json", "build.json"]:
    p = pathlib.Path(name)
    with st.expander(name):
        if p.exists():
            st.json(json.loads(p.read_text(encoding="utf-8")))
        else:
            st.info("File not found, run run_all.py first")

st.caption("Main repo: github.com/AIchaliveret/band-dark-factory")