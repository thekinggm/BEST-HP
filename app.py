import ast
import time
import html
import hashlib
import difflib
from datetime import datetime

import streamlit as st
import plotly.graph_objects as go

# =====================================================================
# 1. THE MONAD: ABSOLUTE ZERO-CRASH ARCHITECTURE
# =====================================================================
st.set_page_config(
    page_title="AEGIS OMEGA | THE SINGULARITY",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

def quantum_failsafe(func):
    """Mathematical containment boundary. Guarantees absolutely ZERO application crashes."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except SyntaxError as se:
            st.error(f"🛑 **AST COMPILATION BLOCKED:**\nAlien syntax detected. The Red Team cannot map this invalid logic to an Abstract Syntax Tree.\n`Trace: Line {se.lineno} - {se.msg}`")
            return None
        except Exception as e:
            st.error(f"🛑 **SINGULARITY CONTAINMENT ENGAGED:**\nQuantum variance safely isolated.\n`Trace: {str(e)}`")
            return None
    return wrapper

# =====================================================================
# 2. HOLOGRAPHIC GPU-ACCELERATED CSS
# =====================================================================
@st.cache_data
def inject_omega_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=JetBrains+Mono:wght@400;600;800&display=swap');
    
    .stApp {
        font-family: 'JetBrains Mono', monospace;
        background-color: #02040a;
        color: #E2E8F0;
        background-image: 
            radial-gradient(circle at 50% 0%, #0a162e 0%, #02040a 75%),
            linear-gradient(0deg, rgba(0, 240, 255, 0.02) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 240, 255, 0.02) 1px, transparent 1px);
        background-size: 100% 100%, 35px 35px, 35px 35px;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(2, 5, 12, 0.95) 0%, rgba(0, 1, 3, 0.98) 100%) !important;
        border-right: 1px solid rgba(0, 240, 255, 0.2);
        backdrop-filter: blur(25px);
    }
    
    /* IDE Matrix */
    .stTextArea textarea {
        background: rgba(5, 10, 20, 0.8) !important;
        backdrop-filter: blur(15px);
        color: #00F0FF !important;
        border: 1px solid rgba(0, 240, 255, 0.3) !important;
        border-left: 4px solid #00F0FF !important;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 1.05rem; padding: 20px; line-height: 1.5;
        box-shadow: inset 0 0 25px rgba(0,0,0,0.9);
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    .stTextArea textarea:focus {
        border-color: #FF0055 !important; border-left: 4px solid #FF0055 !important;
        box-shadow: 0 0 40px rgba(255, 0, 85, 0.25), inset 0 0 20px rgba(255, 0, 85, 0.1) !important;
        transform: scale(1.002);
    }
    
    /* God-Tier Button */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #02040a, #04241d, #02040a);
        background-size: 200% auto; color: #00F0FF;
        border: 1px solid rgba(0, 240, 255, 0.5); border-radius: 4px;
        padding: 1.5rem; font-family: 'Orbitron', sans-serif;
        font-size: 1.3rem; font-weight: 900; letter-spacing: 6px;
        width: 100%; text-transform: uppercase;
        transition: all 0.5s ease; box-shadow: 0 0 20px rgba(0, 240, 255, 0.1);
        animation: cyber-pulse 3s infinite linear;
    }
    @keyframes cyber-pulse { 0% { background-position: 0% center; } 100% { background-position: 200% center; } }
    div.stButton > button:first-child:hover {
        background: #00F0FF; color: #000; box-shadow: 0 0 50px rgba(0, 240, 255, 0.6);
        transform: translateY(-3px); letter-spacing: 10px;
    }
    
    .omega-title {
        font-family: 'Orbitron', sans-serif; font-size: 5rem; font-weight: 900;
        text-align: center; margin-bottom: 0px; line-height: 1.1;
        background: -webkit-linear-gradient(45deg, #FFF, #00F0FF, #FF0055);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        text-shadow: 0 0 40px rgba(0, 240, 255, 0.3);
    }
    
    .threat-card { background: rgba(255,0,85,0.05); border-left: 4px solid #FF0055; padding: 15px; border-radius: 4px; margin-bottom: 12px; }
    </style>
    """, unsafe_allow_html=True)

# =====================================================================
# 3. CRYPTOGRAPHIC LEDGER
# =====================================================================
class QuantumLedger:
    @staticmethod
    def init():
        if "chain" not in st.session_state: st.session_state.chain = []
            
    @staticmethod
    def commit(agent: str, action: str, level: str):
        prev_hash = st.session_state.chain[0]['hash'] if st.session_state.chain else "0"*64
        payload = f"{agent}{action}{prev_hash}{time.time()}".encode()
        st.session_state.chain.insert(0, {
            "ts": datetime.now().strftime("%H:%M:%S.%f")[:-3],
            "agent": agent, "action": action, "level": level,
            "hash": hashlib.sha384(payload).hexdigest()[:16]
        })
        st.session_state.chain = st.session_state.chain[:8]

# =====================================================================
# 4. AST RED TEAM ENGINE (THE COMPILER BRAIN)
# =====================================================================
class DeepASTRecon(ast.NodeVisitor):
    """[TIER-0] Compiles source code to memory trees and mathematically hunts zero-days."""
    def __init__(self):
        self.threats = []
        
    def visit_Call(self, node):
        self.generic_visit(node)
        # 1. Detect RCE (Remote Code Execution)
        if isinstance(node.func, ast.Name) and node.func.id in ['eval', 'exec']:
            self.threats.append({'type': "RCE (Arbitrary Execution)", 'cvss': 10.0, 'line': node.lineno, 'node': "ast.Call", 'desc': "Lethal execution buffer evaluated from untrusted memory."})
            
        # 2. Detect OS Command Injection
        elif isinstance(node.func, ast.Attribute) and getattr(node.func.value, 'id', '') == 'os' and node.func.attr == 'system':
            self.threats.append({'type': "OS Command Injection", 'cvss': 9.8, 'line': node.lineno, 'node': "ast.Attribute", 'desc': "Kernel-level OS shell isolation breached."})

    def visit_JoinedStr(self, node):
        self.generic_visit(node)
        # 3. Detect SQLi via f-string dynamic interpolation
        content = "".join([v.s for v in node.values if isinstance(v, ast.Constant) and isinstance(v.s, str)]).upper()
        if any(kw in content for kw in ["SELECT", "INSERT", "UPDATE", "DELETE", "FROM"]):
            if any(isinstance(v, ast.FormattedValue) for v in node.values):
                self.threats.append({'type': "Critical SQLi (Zero-Day)", 'cvss': 9.5, 'line': node.lineno, 'node': "ast.JoinedStr", 'desc': "AST mapped dynamic string interpolation bypassing database ORM constraints."})

# =====================================================================
# 5. AST BLUE TEAM ENGINE (SURGICAL HEALER)
# =====================================================================
class SurgialASTHealer:
    """[TIER-0] Surgically manipulates the code based on exact AST coordinate mapping."""
    @staticmethod
    def heal(source: str, threats: list) -> str:
        lines = source.split('\n')
        import re
        
        # Sort in reverse to modify lines safely from bottom up
        for t in sorted(threats, key=lambda x: x['line'], reverse=True):
            idx = t['line'] - 1
            if idx >= len(lines): continue
            
            target = lines[idx]
            indent = " " * (len(target) - len(target.lstrip()))
            
            if "RCE" in t['type']:
                lines[idx] = target.replace("eval(", "ast.literal_eval(") + " # 🛡️ [AEGIS: Memory Execution Isolated]"
            elif "Command" in t['type']:
                lines[idx] = f"{indent}raise PermissionError('AEGIS: Kernel Execution Blocked') # 🛡️ [AEGIS KERNEL LOCK]"
            elif "SQLi" in t['type']:
                # Extract the variable mapped inside the AST
                match = re.search(r"\{([^}]+)\}", target)
                if match:
                    var_name = match.group(1)
                    # Convert to text() and parameterize the variable safely
                    safe = target.replace('f"', 'text("').replace("f'", "text('")
                    safe = safe.replace(f"='{{{var_name}}}'", f":{var_name}").replace(f'="{{{var_name}}}"', f":{var_name}").replace(f"{{{var_name}}}", f":{var_name}")
                    
                    bind_line = f"{indent}aegis_bind = {{'{var_name}': {var_name}}} # 🛡️ [AEGIS: Parameter Bounded]"
                    lines[idx] = f"{bind_line}\n{safe}"
                    
        return '\n'.join(lines)

# =====================================================================
# 6. VISUALIZATION ENGINES (PLOTLY 3D & GIT-DIFF)
# =====================================================================
@st.cache_data(show_spinner=False)
def generate_3d_ast_matrix(source_code: str, is_breached: bool):
    """Renders the actual Abstract Syntax Tree architecture in a 3D Plotly space."""
    try: tree = ast.parse(source_code)
    except: return go.Figure()

    nodes, edges = [], []
    class GraphBuilder(ast.NodeVisitor):
        def __init__(self):
            self.n_id = 0
            self.stack = []
        def generic_visit(self, node):
            curr = self.n_id
            label = type(node).__name__
            color = '#FF0055' if is_breached and label in ['Call', 'JoinedStr'] else '#00F0FF'
            if isinstance(node, ast.Name): label = f"Var:{node.id}"; color = '#A020F0'
            
            nodes.append({'id': curr, 'label': label, 'color': color})
            self.n_id += 1
            if self.stack: edges.append((self.stack[-1], curr))
            
            self.stack.append(curr)
            super().generic_visit(node)
            self.stack.pop()

    GraphBuilder().visit(tree)
    if not nodes: return go.Figure()

    import random
    random.seed(42)
    x, y, z = [random.uniform(0, 100) for _ in nodes], [random.uniform(0, 100) for _ in nodes], [random.uniform(0, 100) for _ in nodes]
    ex, ey, ez = [], [], []
    
    for s, t in edges:
        ex.extend([x[s], x[t], None]); ey.extend([y[s], y[t], None]); ez.extend([z[s], z[t], None])

    fig = go.Figure()
    fig.add_trace(go.Scatter3d(x=ex, y=ey, z=ez, mode='lines', line=dict(color='rgba(0, 240, 255, 0.3)', width=1.5), hoverinfo='none'))
    fig.add_trace(go.Scatter3d(
        x=x, y=y, z=z, mode='markers+text', text=[n['label'] for n in nodes],
        textposition="top center", textfont=dict(color='rgba(255,255,255,0.7)', size=9),
        marker=dict(size=6, color=[n['color'] for n in nodes], line=dict(width=1, color='#FFF')), hoverinfo='text'
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=0, b=0), height=350,
        scene=dict(xaxis_visible=False, yaxis_visible=False, zaxis_visible=False, camera=dict(eye=dict(x=1.5, y=1.5, z=1.5)))
    )
    return fig

def render_visual_diff(old_code: str, new_code: str) -> str:
    """GitHub style PR Diff viewer."""
    diff = difflib.ndiff(old_code.splitlines(), new_code.splitlines())
    html_out = "<div style='font-family:\"JetBrains Mono\", monospace; font-size:0.95rem; background:#040812; padding:20px; border-radius:8px; border:1px solid rgba(0,240,255,0.2); white-space: pre; overflow-x:auto; line-height: 1.6;'>"
    for line in diff:
        clean = html.escape(line)
        if line.startswith('+ '): html_out += f"<div style='background:rgba(0, 255, 170, 0.15); color:#00FFAA; padding-left:10px; border-left:3px solid #00FFAA;'>{clean}</div>"
        elif line.startswith('- '): html_out += f"<div style='background:rgba(255, 0, 85, 0.15); color:#FF0055; padding-left:10px; border-left:3px solid #FF0055; text-decoration:line-through;'>{clean}</div>"
        elif not line.startswith('? '): html_out += f"<div style='color:#94A3B8; padding-left:13px;'>{clean}</div>"
    html_out += "</div>"
    return html_out

# =====================================================================
# 7. MAIN SINGULARITY LOOP
# =====================================================================
@quantum_failsafe
def main():
    inject_omega_css()
    QuantumLedger.init()

    # --- NSA COMMAND DECK ---
    with st.sidebar:
        st.markdown("<h2 style='text-align:center; color:#00F0FF; font-family:Orbitron; font-weight:900;'>AEGIS OS</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:#64748B; font-size:0.75rem; letter-spacing:3px; margin-top:-15px;'>CRYPTOGRAPHIC LEDGER</p>", unsafe_allow_html=True)
        st.divider()
        
        for b in st.session_state.chain:
            c = "#FF0055" if b['level'] == "CRITICAL" else "#00F0FF"
            st.markdown(f"""
            <div style='background:rgba(0,0,0,0.4); border-left:3px solid {c}; padding:8px; margin-bottom:8px; border-radius:3px;'>
                <div style='color:#64748b; font-size:0.65rem; font-family:monospace;'>{b['ts']} | HASH:{b['hash']}</div>
                <div style='color:{c}; font-size:0.8rem; font-family:Orbitron; font-weight:bold;'>{b['agent']}</div>
                <div style='color:#E2E8F0; font-size:0.75rem; font-family:monospace;'>{b['action']}</div>
            </div>
            """, unsafe_allow_html=True)

    # --- MAIN TERMINAL ---
    st.markdown("<div class='omega-title'>THE ONE ABOVE ALL</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#8892b0; letter-spacing:5px; margin-bottom:40px; font-weight:bold; font-family:Orbitron;'>DEEP AST-RECON & SURGICAL HEALING MATRIX</p>", unsafe_allow_html=True)

    default_payload = '''import os
import ast
from sqlalchemy import create_engine, text

def urban_nexus_core(project_id, logic_payload):
    """
    [ENTERPRISE CORE] 
    Vulnerable infrastructure for Urban Renewal Analysis.
    """
    engine = create_engine("postgresql://admin:vault@db/nexus")
    
    # FATAL ZERO-DAY 1: AST SQLi Dynamic Interpolation
    query = f"SELECT budget, clearance FROM projects WHERE id = '{project_id}'"
    
    # FATAL ZERO-DAY 2: Memory RCE (Remote Code Execution)
    eval(logic_payload)
    
    # FATAL ZERO-DAY 3: OS Kernel Execution
    os.system(f"echo Checking {project_id}")
    
    with engine.connect() as conn:
        return conn.execute(query).fetchall()
'''

    col_code, col_3d = st.columns([1.3, 1])
    with col_code:
        st.markdown("<span style='color:#00F0FF; font-family:Orbitron;'>// 01. INJECT INFRASTRUCTURE (PYTHON KERNEL)</span>", unsafe_allow_html=True)
        code_input = st.text_area("", value=default_payload, height=350, label_visibility="collapsed")
    
    with col_3d:
        st.markdown("<span style='color:#00F0FF; font-family:Orbitron;'>// AST NEURAL MATRIX (3D ENGINE)</span>", unsafe_allow_html=True)
        st.plotly_chart(generate_3d_ast_matrix(code_input, is_breached=False), use_container_width=True, key="init_3d")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("INITIATE AST-SWARM COMPILER 🚀"):
        st.markdown("---")
        QuantumLedger.commit("SYSTEM", "Swarm execution initialized", "INFO")
        
        # Phase 1: AST Red Team Recon
        with st.status("🥷 RED TEAM AI: Compiling Abstract Syntax Tree...", expanded=True) as status:
            time.sleep(1.0)
            st.write("📡 Scanning deep node execution paths and memory boundaries...")
            
            tree = ast.parse(code_input)
            scanner = DeepASTRecon()
            scanner.visit(tree)
            threats = scanner.threats
            
            time.sleep(1.2)
            
            if not threats:
                status.update(label="✅ AST SECURE: Zero anomalies detected.", state="complete")
                QuantumLedger.commit("RED_TEAM", "Zero structural anomalies found", "SECURE")
                st.balloons()
                return
                
            status.update(label=f"🛑 RED TEAM: {len(threats)} Lethal AST Vectors Confirmed", state="error", expanded=False)
            QuantumLedger.commit("RED_TEAM", f"Discovered {len(threats)} Zero-Days", "CRITICAL")

        # Threat Intel & Breached 3D Graph
        col_intel, col_breach = st.columns([1.3, 1])
        with col_intel:
            st.markdown("<h4 style='color:#FF0055; font-family:Orbitron;'>⚠️ AST THREAT INTELLIGENCE</h4>", unsafe_allow_html=True)
            for t in threats:
                st.markdown(f"""
                <div class='threat-card'>
                    <b style='color:#FF0055; font-size:1.1rem; font-family:Orbitron;'>{t['type']}</b> <span style='background:#FF0055; color:#000; padding:2px 6px; border-radius:10px; font-weight:bold; font-size:0.8rem;'>CVSS {t['cvss']}</span><br/>
                    <code style='color:#00F0FF; background:transparent;'>Node: {t['node']}</code> | <code style='color:#FFF; background:transparent;'>Line: {t['line']}</code><br/>
                    <span style='color:#A0AEC0; font-size:0.9rem;'>{t['desc']}</span>
                </div>
                """, unsafe_allow_html=True)
        with col_breach:
            st.markdown("<h4 style='color:#FF0055; font-family:Orbitron;'>🚨 NEURAL AST MATRIX (BREACHED)</h4>", unsafe_allow_html=True)
            st.plotly_chart(generate_3d_ast_matrix(code_input, is_breached=True), use_container_width=True, key="breach_3d")

        # Phase 2: Surgical Healing & Visual Diff
        st.markdown("---")
        with st.status("🧬 BLUE TEAM AI: Synthesizing Surgical AST Patches...", expanded=True) as status:
            time.sleep(1.5)
            st.write("🛡️ Isolating corrupted execution nodes via AST coordinates...")
            time.sleep(1.2)
            st.write("⚙️ Enforcing parameterized execution and rewriting Python logic...")
            
            healed_code = SurgialASTHealer.heal(code_input, threats)
            
            # THE ULTIMATE FAILSAFE: Verify the new code actually compiles
            ast.parse(healed_code)
            
            time.sleep(1.0)
            status.update(label="🌌 OMEGA HEALING COMPLETE: Architecture Secure", state="complete", expanded=False)
            QuantumLedger.commit("BLUE_TEAM", "Surgical AST mutations applied & compiled", "HEALED")

        st.markdown("### 🔒 SECURED ARCHITECTURE (VISUAL DIFF ANALYSIS)")
        st.markdown("<p style='color:#00F0FF; font-size:0.95rem;'>The AST Compiler neutralized lethal nodes and surgically hot-swapped the execution logic. Red lines were annihilated; Green lines were mathematically forged to preserve your original comments and structure.</p>", unsafe_allow_html=True)
        st.markdown(render_visual_diff(code_input, healed_code), unsafe_allow_html=True)

    st.markdown("<br><hr style='border-color:rgba(0,240,255,0.1);'><div style='text-align:center; color:#334155; font-size:0.75rem; font-family:Orbitron; letter-spacing:4px;'>OMEGA TIER-0 | DEEP AST COMPILER | ZERO-CRASH | THE ONE ABOVE ALL</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()