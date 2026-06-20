import streamlit as st
from hash_utils import generate_hash, compare_hashes

st.set_page_config(page_title="File Hash Integrity Checker")
st.title("File Hash Integrity Checker")

uploaded = st.file_uploader("Select a file to hash")
algo = st.radio("Algorithm", ["md5", "sha256", "sha512"], index=1, horizontal=True)

if uploaded:
    if st.button("Generate Hash"):
        file_bytes = uploaded.read()
        result = generate_hash(file_bytes, algo)
        st.session_state["hash_result"] = result

if "hash_result" in st.session_state:
    st.code(st.session_state["hash_result"], language=None)
    st.subheader("Verify Integrity")
    known = st.text_input("Paste known hash here:")
    if st.button("Verify"):
        if compare_hashes(st.session_state["hash_result"], known):
            st.success("Hashes match - file is intact")
        else:
            st.error("Hashes differ - file may be modified")