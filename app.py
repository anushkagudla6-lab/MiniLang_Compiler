
import streamlit as st
import pandas as pd

from compiler import MiniLangCompiler


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MiniLang Compiler",
    page_icon="💻",
    layout="wide"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

h1 {
    color: #172554;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    padding: 10px 25px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("💻 MiniLang Compiler")

st.write(
    "A Mini Compiler for a Custom Programming Language"
)

st.caption(
    "Lexical Analysis → Syntax Analysis → Semantic Analysis "
    "→ Intermediate Code → Optimization → Target Code → Execution"
)

st.divider()


# ==========================================
# DEFAULT PROGRAM
# ==========================================

default_code = """let a = 10;
let b = 20;
let sum = a + b * 2;
print(sum);
"""


# ==========================================
# CODE EDITOR
# ==========================================

st.subheader("📝 Source Code Editor")

source_code = st.text_area(
    "Write your MiniLang program here:",
    value=default_code,
    height=250,
    key="source_code"
)


# ==========================================
# COMPILE BUTTON
# ==========================================

if st.button("▶ Compile and Run", use_container_width=True):

    if not source_code.strip():

        st.error("Please enter a MiniLang program.")

    else:

        compiler = MiniLangCompiler()

        with st.spinner("Compiling your program..."):

            result = compiler.compile_and_run(source_code)

        st.session_state["compile_result"] = result


# ==========================================
# DISPLAY COMPILATION RESULTS
# ==========================================

if "compile_result" in st.session_state:

    result = st.session_state["compile_result"]

    st.divider()

    st.subheader("📊 Compilation Results")

    # ======================================
    # COMPILATION STATUS
    # ======================================

    if result["success"]:

        st.success(
            "Compilation and Execution Completed Successfully!"
        )

    elif result["stage"] == "Code Execution":

        st.warning("Compilation Successful!")

        st.error("Program Execution Failed!")

        st.write(
            "All six compilation phases completed successfully."
        )

        st.write("❌ 7. Code Execution")

        st.error(f"Runtime Error: {result['error']}")

    else:

        st.error("Compilation Failed!")

        st.warning(f"Failed Stage: {result['stage']}")

        st.error(f"Error: {result['error']}")

    # ======================================
    # COMPILER PHASES
    # ======================================

    st.markdown("### Compiler Phases")

    phase_names = [
        "1. Lexical Analysis",
        "2. Syntax Analysis",
        "3. Semantic Analysis",
        "4. Intermediate Code Generation",
        "5. Code Optimization",
        "6. Target Code Generation",
        "7. Code Execution"
    ]

    failed_stages = {
        "Lexical Analysis": 0,
        "Syntax Analysis": 1,
        "Semantic Analysis": 2,
        "Intermediate Code Generation": 3,
        "Code Optimization": 4,
        "Target Code Generation": 5,
        "Code Execution": 6
    }

    failed_index = failed_stages.get(result["stage"])

    for index, phase in enumerate(phase_names):

        if result["success"]:

            st.write("✅", phase)

        elif result["stage"] == "Code Execution":

            if index < 6:
                st.write("✅", phase)
            else:
                st.write("❌", phase)

        elif failed_index is not None:

            if index < failed_index:
                st.write("✅", phase)

            elif index == failed_index:
                st.write("❌", phase)

            else:
                st.write("⏳", phase)

    # ======================================
    # RESULT TABS
    # ======================================

    tabs = st.tabs([
        "Tokens",
        "Syntax Tree",
        "Symbol Table",
        "Intermediate Code",
        "Optimized Code",
        "Target Code",
        "Output"
    ])

    # ======================================
    # TAB 1: TOKENS
    # ======================================

    with tabs[0]:

        st.subheader("Lexical Analysis")

        if result["tokens"]:

            token_df = pd.DataFrame(result["tokens"])

            st.dataframe(
                token_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No tokens available.")

    # ======================================
    # TAB 2: ABSTRACT SYNTAX TREE
    # ======================================

    with tabs[1]:

        st.subheader("Abstract Syntax Tree (AST)")

        if result["ast"]:

            st.code(
                result["ast"],
                language="text"
            )

        else:

            st.info("AST is not available.")

    # ======================================
    # TAB 3: SYMBOL TABLE
    # ======================================

    with tabs[2]:

        st.subheader("Semantic Analysis - Symbol Table")

        if result["symbol_table"]:

            symbol_df = pd.DataFrame(
                list(result["symbol_table"].items()),
                columns=["Variable", "Status"]
            )

            st.dataframe(
                symbol_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No symbol table available.")

    # ======================================
    # TAB 4: INTERMEDIATE CODE
    # ======================================

    with tabs[3]:

        st.subheader("Three Address Code")

        if result["intermediate_code"]:

            st.code(
                "\n".join(result["intermediate_code"]),
                language="text"
            )

        else:

            st.info("Intermediate code is not available.")

    # ======================================
    # TAB 5: OPTIMIZED CODE
    # ======================================

    with tabs[4]:

        st.subheader("Optimized Intermediate Code")

        if result["optimized_code"]:

            st.code(
                "\n".join(result["optimized_code"]),
                language="text"
            )

        else:

            st.info("Optimized code is not available.")

    # ======================================
    # TAB 6: TARGET CODE
    # ======================================

    with tabs[5]:

        st.subheader("Generated Python Code")

        if result["target_code"]:

            st.code(
                result["target_code"],
                language="python"
            )

        else:

            st.info("Target code is not available.")

    # ======================================
    # TAB 7: OUTPUT
    # ======================================

    with tabs[6]:

        st.subheader("Program Execution Output")

        if result["success"]:

            st.success("Program executed successfully!")

            st.code(
                result["output"],
                language="text"
            )

        elif result["stage"] == "Code Execution":

            st.warning("Compilation was successful.")

            st.error(
                "Execution failed due to a runtime error."
            )

            st.code(
                result["error"],
                language="text"
            )

        else:

            st.info(
                "Program execution was not performed."
            )

            st.write(result["error"])


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "MiniLang Compiler | Compiler Design Project | Python + Streamlit"
)
