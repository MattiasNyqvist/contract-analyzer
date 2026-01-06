"""
Sidebar UI components

Copyright (c) 2025 Mattias Nyqvist
Licensed under the MIT License
"""

import streamlit as st
from version import __version__, __author__, __license__


def render_mode_selector():
    """Render main mode selector."""
    st.sidebar.subheader("Analysis Mode")

    mode = st.sidebar.radio(
        "What would you like to do?",
        options=['single', 'comparison', 'clause'],
        format_func=lambda x: {
            'single': '📄 Analyze One Contract',
            'comparison': '📊 Compare Two Contracts',
            'clause': '🔍 Deep Dive: Specific Clause'
        }[x],
        index=0,
        help="Choose your analysis mode"
    )

    return mode


def render_single_contract_options():
    """Render options for single contract analysis."""
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Analysis Detail**")
    
    analysis_detail = st.sidebar.radio(
        "Level of Detail",
        options=['full', 'quick'],
        format_func=lambda x: {
            'full': 'Full Analysis (Comprehensive)',
            'quick': 'Quick Summary (Fast)'
        }[x],
        index=0,
        help="Choose analysis depth",
        label_visibility="collapsed"
    )
    
    st.sidebar.info("💡 Upload one contract to get comprehensive risk analysis")
    
    return analysis_detail


def render_clause_selector():
    """Render clause type selector for deep dive mode."""
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Clause Selection**")
    
    from config.settings import CLAUSE_TYPES
    
    clause_type = st.sidebar.selectbox(
        "Which clause to analyze?",
        options=CLAUSE_TYPES,
        index=0,
        help="Select the specific clause type for deep analysis",
        label_visibility="collapsed"
    )
    
    st.sidebar.info(f"💡 Upload one contract to analyze the {clause_type} clause in detail")
    
    return clause_type


def render_comparison_info():
    """Render info for comparison mode."""
    st.sidebar.markdown("---")
    st.sidebar.info("💡 Upload two contracts to compare terms, risks, and clauses side-by-side")


def render_footer():
    """Render footer in sidebar."""
    st.sidebar.markdown("---")
    st.sidebar.caption(f"**Version:** {__version__}")
    st.sidebar.caption(f"© 2025 {__author__}")
    st.sidebar.caption(f"{__license__} License")


def render_sidebar():
    """Render complete sidebar with mode-based options."""

    # Title and Logo at the top
    st.sidebar.markdown("""
        <div style="display: flex; align-items: center; margin-bottom: 1rem;">
            <svg width="40" height="34" viewBox="0 0 53 44" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin-right: 12px;">
                <path d="M23.2997 0L52.0461 28.6301V44H38.6311V34.1553L17.7522 13.3607L13.415 13.3607L13.415 44H0L0 0L23.2997 0ZM38.6311 15.2694V0L52.0461 0V15.2694L38.6311 15.2694Z" fill="#1e3a8a"></path>
            </svg>
            <h1 style="color: #1e3a8a; margin: 0; font-size: 1.75rem; font-weight: 700;">Contract Analyzer</h1>
        </div>
        <p style="color: #6b7280; font-size: 0.9rem; margin-top: -0.5rem; margin-bottom: 1.5rem;">
            AI-powered contract analysis
        </p>
    """, unsafe_allow_html=True)

    # Main mode selector
    mode = render_mode_selector()
    
    # Mode-specific options (directly under mode selector)
    analysis_detail = None
    clause_type = None
    
    if mode == 'single':
        analysis_detail = render_single_contract_options()
        
    elif mode == 'comparison':
        render_comparison_info()
        
    elif mode == 'clause':
        clause_type = render_clause_selector()
    
    # Footer (at bottom)
    render_footer()
    
    return {
        'mode': mode,
        'analysis_detail': analysis_detail,
        'clause_type': clause_type
    }


def show_welcome():
    """Show welcome screen when no contract is uploaded."""
    st.info("Upload a contract to begin analysis")

    # SVG icons
    page_icon = '''<svg width="20" height="20" viewBox="0 0 24 24" stroke-width="1.5" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; margin-right: 8px;"><path d="M4 21.4V2.6C4 2.26863 4.26863 2 4.6 2H16.2515C16.4106 2 16.5632 2.06321 16.6757 2.17574L19.8243 5.32426C19.9368 5.43679 20 5.5894 20 5.74853V21.4C20 21.7314 19.7314 22 19.4 22H4.6C4.26863 22 4 21.7314 4 21.4Z" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M8 10L16 10" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M8 18L16 18" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M8 14L12 14" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M16 2V5.4C16 5.73137 16.2686 6 16.6 6H20" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'''
    graph_icon = '''<svg width="20" height="20" stroke-width="1.5" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; margin-right: 8px;"><path d="M20 20H4V4" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M4 16.5L12 9L15 12L19.5 7.5" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'''
    search_icon = '''<svg width="20" height="20" viewBox="0 0 24 24" stroke-width="1.5" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align: middle; margin-right: 8px;"><path d="M20.5 20.5L22 22" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M15 18C15 19.6569 16.3431 21 18 21C18.8299 21 19.581 20.663 20.1241 20.1185C20.6654 19.5758 21 18.827 21 18C21 16.3431 19.6569 15 18 15C16.3431 15 15 16.3431 15 18Z" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M20 12V5.74853C20 5.5894 19.9368 5.43679 19.8243 5.32426L16.6757 2.17574C16.5632 2.06321 16.4106 2 16.2515 2H4.6C4.26863 2 4 2.26863 4 2.6V21.4C4 21.7314 4.26863 22 4.6 22H11" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M16 2V5.4C16 5.73137 16.2686 6 16.6 6H20" stroke="#1e3a8a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>'''

    with st.expander("ℹ️ **How It Works & What We Analyze**", expanded=True):
        st.markdown("### How It Works")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"#### {page_icon} Single Analysis", unsafe_allow_html=True)
            st.markdown("""
            - Upload one contract
            - Get full risk assessment
            - AI-powered insights
            - Export detailed report
            """)

        with col2:
            st.markdown(f"#### {graph_icon} Comparison", unsafe_allow_html=True)
            st.markdown("""
            - Upload two contracts
            - Side-by-side comparison
            - Identify differences
            - Which is better?
            """)

        with col3:
            st.markdown(f"#### {search_icon} Clause Deep Dive", unsafe_allow_html=True)
            st.markdown("""
            - Upload one contract
            - Choose specific clause
            - Detailed analysis
            - Improvement tips
            """)

        st.markdown("---")

        st.markdown("### What We Analyze")
        st.markdown("""
        **Risk Assessment:**
        - Payment terms and conditions
        - Liability clauses
        - Termination rights
        - Confidentiality obligations
        - Intellectual property rights

        **Red Flags:**
        - Unusual or unfavorable terms
        - Missing critical clauses
        - Ambiguous language
        - Potential legal issues

        **Recommendations:**
        - Suggested improvements
        - Negotiation points
        - Risk mitigation strategies
        """)