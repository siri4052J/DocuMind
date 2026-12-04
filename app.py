import os, hashlib, json
from html import escape
import streamlit as st
from config import GROQ_MODEL
from document_processor import extract_pdf, chunk_pages
from embeddings import Embedder
from vector_store import VectorStore
from rag_engine import answer_question
from database import History
from groq import Groq

st.set_page_config(page_title='DocuMind | Intelligence workspace', page_icon='◈', layout='wide')
@st.cache_resource
def get_embedder():
    return Embedder()

st.markdown('''<style>

:root {color-scheme:dark;}
.stApp {background:radial-gradient(ellipse at 90% 0%,#15233a 0%,transparent 42%),#090e1b;color:#e7edf8;font-family:system-ui,-apple-system,BlinkMacSystemFont,sans-serif;}
[data-testid="stHeader"] {background:#090e1be8;}
[data-testid="stSidebar"] {background:#101827;border-right:1px solid #263449;}
[data-testid="stSidebar"] .stMarkdown p {color:#c2cde0;}
.block-container {max-width:1180px;padding-top:3.4rem;padding-bottom:5rem;}
.stApp h1,.stApp h2,.stApp h3 {letter-spacing:-.045em;color:#f5f8ff;font-weight:750;}
.stApp [data-testid="stCaptionContainer"] p {color:#a6b5cd;}
.dm-brand {font-size:25px;font-weight:800;letter-spacing:-1.2px;color:#f6f5ff;display:flex;align-items:center;gap:10px;margin:8px 0 24px;}
.dm-logo {display:inline-grid;place-items:center;width:38px;height:38px;border-radius:12px;background:linear-gradient(140deg,#818cf8,#0891b2);color:white;font-size:25px;box-shadow:0 4px 22px #22d3ee30;}
.dm-eyebrow {font-size:11px;letter-spacing:.16em;font-weight:750;color:#a5b4fc;text-transform:uppercase;}
.dm-hero {position:relative;overflow:hidden;background:radial-gradient(ellipse at 95% 10%,#16445a 0%,transparent 55%),radial-gradient(ellipse at 0% 100%,#292653 0%,transparent 65%),#141d36;border:1px solid #354561;border-radius:24px;padding:36px;margin:8px 0 24px;box-shadow:0 18px 50px #0003;}
.dm-hero h1 {font-size:clamp(30px,5vw,52px);line-height:1.08;margin:15px 0;padding:0;color:#f6f8ff;letter-spacing:-.055em;}
.dm-gradient {color:#67e8f9;background:linear-gradient(100deg,#a5b4fc,#67e8f9,#6ee7b7);background-clip:text;-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.dm-hero p {color:#b9c8df;font-size:16px;line-height:1.65;margin:0;max-width:650px;}
.dm-pill {display:inline-block;border:1px solid #53558a;background:#25294b;border-radius:30px;padding:6px 12px;font-size:11px;font-weight:650;color:#c7d2fe;margin:0 6px 8px 0;}
.dm-pill:nth-child(2){color:#99f6e4;background:#123b40;border-color:#28635f}.dm-pill:nth-child(3){color:#fde68a;background:#393222;border-color:#6b5730}
.dm-card {background:linear-gradient(145deg,#19263b,#131c2c);border:1px solid #30415a;border-radius:17px;padding:20px;min-height:120px;box-shadow:0 8px 24px #0002;}
.dm-card .label {color:#b9c8df;font-size:12px;font-weight:650;letter-spacing:.025em;}
.dm-card .value {color:var(--accent,#a5b4fc);font-size:34px;font-weight:750;letter-spacing:-1.5px;margin:7px 0;font-variant-numeric:tabular-nums;}
.dm-card .detail {color:#a6b5cd;font-size:12px;line-height:1.5;}
.dm-file {border:1px solid #30415a;border-radius:14px;background:#131e30;padding:15px 18px;margin:0 0 14px;overflow-wrap:anywhere;color:#e5e7f2;}
.dm-ready {color:#6ee7b7;font-size:12px;}
.dm-meta {display:flex;gap:8px;flex-wrap:wrap;margin:12px 0;}
.dm-meta span {background:#20294a;border:1px solid #414e79;color:#c7d2fe;padding:6px 11px;border-radius:8px;font-size:12px;}
.dm-meta span:nth-child(2){background:#12353e;border-color:#285761;color:#a5f3fc}.dm-meta span:nth-child(3){background:#17352e;border-color:#28594a;color:#a7f3d0}
[data-testid="stChatMessage"] {background:#131c2c;border:1px solid #30415a;border-radius:17px;padding:18px;margin:10px 0;}
[data-testid="stChatMessage"] p {line-height:1.75;}
[data-testid="stExpander"] {background:#111c2c;border:1px solid #30415a;border-radius:12px;}
[data-testid="stFileUploaderDropzone"] {background:#17253b;border:1px dashed #6477a5;border-radius:14px;}
.stButton button,.stDownloadButton button {border:1px solid #43567a;border-radius:11px;background:#202e49;color:#e8efff;transition:background .15s,border-color .15s;}
.stButton button:hover,.stDownloadButton button:hover {border-color:#67e8f9;background:#233d56;color:#fff;}
[data-testid="stChatInput"] {border-radius:14px;}
.stTabs [data-baseweb="tab-list"] {gap:22px;border-bottom:1px solid #30415a;}
.stTabs [data-baseweb="tab"] {font-weight:650;padding:12px 3px;}
@media(max-width:640px){.block-container{padding-top:2.5rem}.dm-hero{padding:20px}.dm-card{min-height:95px;padding:12px}.dm-card .value{font-size:26px}}
@media(prefers-reduced-motion:reduce){.stButton button,.stDownloadButton button{transition:none}}
</style>''',unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="dm-brand"><span class="dm-logo">◈</span>DocuMind</div><div class="dm-eyebrow">Workspace / 01</div>',unsafe_allow_html=True)
    st.subheader('Documents')
    file=st.file_uploader('Upload a text-based PDF',type=['pdf'])
    st.caption('PDF only · 30 MB limit · OCR not included')
    st.divider()
    st.markdown('**Retrieval settings**')
    k=st.slider('Retrieved chunks',1,10,5,help='Maximum excerpts retrieved per query.')
    st.caption('Cosine similarity measures embedding closeness, not answer accuracy.')
    with st.expander('Privacy & data handling'):
        st.write('Questions and retrieved excerpts are sent to Groq. History stores excerpts locally. Avoid confidential documents.')
    st.caption('DocuMind · Local workspace')

st.markdown('<div class="dm-hero"><div class="dm-eyebrow">✦ Your knowledge, reimagined</div><h1>Beyond reading.<br><span class="dm-gradient">Start understanding.</span></h1><p>Turn documents into searchable knowledge. Ask questions, explore evidence and trace answers back to the source.</p><div style="margin-top:18px"><span class="dm-pill">✦ AI-powered</span><span class="dm-pill">◆ Local embeddings</span><span class="dm-pill">↗ Page-level evidence</span></div></div>',unsafe_allow_html=True)
if not file:
    st.subheader('Start with a document')
    st.write('Upload a text-based PDF in the sidebar to create your searchable workspace.')
    for col,title,desc in zip(st.columns(3),['01 / Upload','02 / Explore','03 / Verify'],['Index your PDF locally.','Ask questions or search by meaning.','Inspect page-level source excerpts.']):
        with col:
            st.markdown(f'<div class="dm-card"><div class="label">{title}</div><div style="margin-top:12px;color:#e5e7f2">{desc}</div></div>',unsafe_allow_html=True)
    st.info('Privacy: questions and retrieved excerpts are sent to Groq. Avoid confidential documents.')
    st.stop()
raw=file.getvalue(); docid=hashlib.sha256(raw).hexdigest()
if st.session_state.get('docid')!=docid:
    try:
        with st.spinner('Building your semantic index…'):
            pages=extract_pdf(raw); chunks=chunk_pages(pages)
            store=VectorStore(chunks,get_embedder())
        st.session_state.update(docid=docid,store=store,stats=(len(pages),sum(len(p.split()) for p in pages),len(chunks)))
    except Exception as e:
        st.error(f'Indexing failed: {type(e).__name__}: {e}'); st.stop()
store=st.session_state.store
history=History(); records=history.list(docid)
st.markdown(f'<div class="dm-file"><span class="dm-eyebrow">Active document</span><br><strong>{escape(file.name)}</strong> &nbsp; <span class="dm-ready">● Indexed</span></div>',unsafe_allow_html=True)
for col,label,value,detail,accent in zip(st.columns(3),['PDF pages','Extracted words','Indexed chunks'],st.session_state.stats,['Document length','Text available for search','Semantic retrieval units'],['#a5b4fc','#67e8f9','#6ee7b7']):
    col.markdown(f'<div class="dm-card" style="--accent:{accent}"><div class="label">{label}</div><div class="value">{value:,}</div><div class="detail">{detail}</div></div>',unsafe_allow_html=True)
with st.sidebar:
    st.divider()
    st.markdown('**Conversation**')
    st.caption(f'{len(records)} saved exchanges for this document')
    if records:
        st.download_button('Export JSON',json.dumps(records,indent=2),file_name='documind_history.json',mime='application/json',use_container_width=True)
    with st.expander('Manage history'):
        confirm=st.checkbox('Confirm deletion for this document')
        if st.button('Clear document history',disabled=not confirm):
            history.clear(docid); st.rerun()
chat,search=st.tabs(['Document assistant','Semantic search'])
with search:
    st.subheader('Explore evidence')
    st.caption('Search by meaning and inspect the original extracted text.')
    query=st.text_input('Search document by meaning',placeholder='Search for a concept, topic or phrase…')
    if query.strip():
        for i,(c,s) in enumerate(store.search(query,k),1):
            with st.expander(f'{i:02d}  ·  PDF page {c.page}  ·  cosine similarity {s:.3f}'):
                st.text(c.text)
with chat:
    st.subheader('Document assistant')
    st.caption('Grounded in retrieved excerpts. Verify important claims against the original PDF.')
    if not records:
        st.markdown('**What would you like to discover?**')
        st.caption('Try asking for key findings, a specific fact or a summary with citations.')
    for r in records:
        with st.chat_message('user'):
            st.write(r['question'])
        with st.chat_message('assistant'):
            st.markdown(r['answer'])
            latency=escape(str(r['latency'])); tokens=escape(str(r['tokens'] if r['tokens'] is not None else 'Unavailable'))
            st.markdown(f'<div class="dm-meta"><span>Generation · {latency} s</span><span>API tokens · {tokens}</span><span>Retrieved · {len(r["sources"])} excerpts</span></div>',unsafe_allow_html=True)
            st.markdown('**Source evidence**')
            st.caption('Source IDs match answer citations. Not all retrieved excerpts are cited.')
            if r['citation_warning']: st.warning('Citations missing or invalid. Verify against the evidence.')
            for s in r['sources']:
                with st.expander(f"{s['id']}  ·  PDF page {s['page']}  ·  similarity {s['similarity']:.3f}"):
                    st.text(s['text'])
    suggested=None
    if not records:
        for col,(label,prompt) in zip(st.columns(2), [('✦ Summarize','Summarize the document with source citations.'),('◆ Key insights','Identify the key insights in this document with citations.')]):
            if col.button(label,use_container_width=True): suggested=prompt
        for col,(label,prompt) in zip(st.columns(2), [('↗ Extract facts','Extract important facts from the document with citations.'),('◎ Explore evidence','What evidence supports the main claims in the document?')]):
            if col.button(label,use_container_width=True): suggested=prompt
    question=st.chat_input('Ask anything about this document…') or suggested
    if question and question.strip():
        if not os.getenv('GROQ_API_KEY'): st.error('Set GROQ_API_KEY in .env and restart the app.')
        else:
            try:
                with st.spinner('Retrieving evidence and generating answer…'):
                    previous=[r['question'] for r in records[-3:]]
                    hits=store.search(' '.join(previous[-1:]+[question]),k)
                    result=answer_question(Groq(api_key=os.environ['GROQ_API_KEY']),GROQ_MODEL,question,hits,previous)
                    history.add(docid,question,result)
                st.rerun()
            except Exception as e: st.error(f'Answer generation failed ({type(e).__name__}). Check API key, model, quota and connectivity.')
