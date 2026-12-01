import streamlit as st


def header_home():

    logo_url = 'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect x="6" y="6" width="108" height="108" rx="26" fill="rgb(24,31,74)" stroke="rgb(88,101,242)" stroke-width="4"/><path d="M26 40 V26 H40 M80 26 H94 V40 M94 80 V94 H80 M40 94 H26 V80" fill="none" stroke="rgb(56,189,248)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="54" cy="48" r="13" fill="none" stroke="rgb(240,244,255)" stroke-width="4.5"/><path d="M35 80 C35 67 73 67 73 80" fill="none" stroke="rgb(240,244,255)" stroke-width="4.5" stroke-linecap="round"/><line x1="82" y1="44" x2="82" y2="66" stroke="rgb(52,211,153)" stroke-width="4.5" stroke-linecap="round"/><line x1="90" y1="50" x2="90" y2="60" stroke="rgb(56,189,248)" stroke-width="4.5" stroke-linecap="round"/><circle cx="88" cy="86" r="13" fill="rgb(16,185,129)"/><path d="M82 86 L86 90 L94 82" fill="none" stroke="rgb(255,255,255)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    
    st.markdown(f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap');
            div[data-testid="stMarkdownContainer"] .bioattend-home-title,
            div[data-testid="stMarkdownContainer"] .bioattend-home-title span {{
                font-family: 'Poppins', 'Segoe UI', Arial, sans-serif !important;
                font-weight: 700 !important;
                font-size: 40px !important;
                letter-spacing: 0.6px !important;
                line-height: 1.2 !important;
            }}
        </style>
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <img src='{logo_url}' style='height:92px; margin-bottom:14px;' />
            <div class="bioattend-home-title" style='text-align:center; color:#FFFFFF;'>BioAttend <span style='color:#4ADE80;'>AI</span></div>
        </div>   
                
                """, unsafe_allow_html=True)


def header_dashboard():

    logo_url = 'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect x="6" y="6" width="108" height="108" rx="26" fill="rgb(24,31,74)" stroke="rgb(88,101,242)" stroke-width="4"/><path d="M26 40 V26 H40 M80 26 H94 V40 M94 80 V94 H80 M40 94 H26 V80" fill="none" stroke="rgb(56,189,248)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="54" cy="48" r="13" fill="none" stroke="rgb(240,244,255)" stroke-width="4.5"/><path d="M35 80 C35 67 73 67 73 80" fill="none" stroke="rgb(240,244,255)" stroke-width="4.5" stroke-linecap="round"/><line x1="82" y1="44" x2="82" y2="66" stroke="rgb(52,211,153)" stroke-width="4.5" stroke-linecap="round"/><line x1="90" y1="50" x2="90" y2="60" stroke="rgb(56,189,248)" stroke-width="4.5" stroke-linecap="round"/><circle cx="88" cy="86" r="13" fill="rgb(16,185,129)"/><path d="M82 86 L86 90 L94 82" fill="none" stroke="rgb(255,255,255)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    
    st.markdown(f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap');
            div[data-testid="stMarkdownContainer"] .bioattend-dash-title,
            div[data-testid="stMarkdownContainer"] .bioattend-dash-title span {{
                font-family: 'Poppins', 'Segoe UI', Arial, sans-serif !important;
                font-weight: 700 !important;
                font-size: 24px !important;
                letter-spacing: 0.4px !important;
                line-height: 1.2 !important;
                white-space: nowrap !important;
            }}
        </style>
        <div style="display:flex; align-items:center; justify-content:center; gap:12px">
            <img src='{logo_url}' style='height:64px;' />
            <div class="bioattend-dash-title" style='text-align:left; color:#1E293B;'>BioAttend<br/><span style='color:#10B981;'>AI</span></div>
        </div>   
                
                """, unsafe_allow_html=True)