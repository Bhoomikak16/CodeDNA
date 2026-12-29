import re
import difflib
import keyword
import pandas as pd
import streamlit as st

st.set_page_config(page_title="CodeDNA Engine", layout="wide")


# ---------------------------------------------------------
# 1. TOKEN NORMALIZATION ENGINE
# ---------------------------------------------------------
def remove_comments_and_blank_lines(code: str) -> str:
    """Strips Python (#) and C/Java (//, /* */) comments."""
    code = re.sub(r"/\*[\s\S]*?\*/", "", code)
    cleaned_lines = []
    for line in code.splitlines():
        line = re.sub(r"(#|//).*$", "", line)
        if line.strip():
            cleaned_lines.append(line.strip())
    return "\n".join(cleaned_lines)


def tokenize_and_normalize(code: str):
    """
    Converts raw code into structural tokens (CodeDNA):
    - Keeps keywords (if, for, return, def, etc.) and operators
    - Replaces variable/function names with VAR_1, VAR_2, ...
    - Replaces numbers with NUM and strings with STR
    """
    cleaned = remove_comments_and_blank_lines(code)
    cleaned = re.sub(r'(".*?"|\'.*?\')', " STR ", cleaned)
    raw_tokens = re.findall(
        r"[A-Za-z_][A-Za-z0-9_]*|\d+|==|!=|<=|>=|[+\-*/=<>():,{}[\]]",
        cleaned,
    )

    keywords_set = set(keyword.kwlist) | {
        "int", "float", "double", "char", "void", "public", "private",
        "static", "main", "printf", "scanf", "print", "System", "out", "println",
    }

    var_map = {}
    var_counter = 1
    normalized_tokens = []

    for tok in raw_tokens:
        if tok == "STR":
            normalized_tokens.append("STR")
        elif tok.isdigit():
            normalized_tokens.append("NUM")
        elif tok in keywords_set or not re.match(r"^[A-Za-z_]", tok):
            normalized_tokens.append(tok)
        else:
            if tok not in var_map:
                var_map[tok] = f"VAR_{var_counter}"
                var_counter += 1
            normalized_tokens.append(var_map[tok])

    return normalized_tokens, var_map


# ---------------------------------------------------------
# 2. LONGEST COMMON SUBSEQUENCE (Dynamic Programming)
# ---------------------------------------------------------
def compute_lcs(seq_a, seq_b):
    """
    Builds the (m+1) x (n+1) DP table for LCS.
    Time Complexity:  O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(seq_a), len(seq_b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq_a[i - 1] == seq_b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    lcs_tokens = []
    i, j = m, n
    while i > 0 and j > 0:
        if seq_a[i - 1] == seq_b[j - 1]:
            lcs_tokens.append(seq_a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_tokens.reverse()
    return dp[m][n], lcs_tokens, dp


def get_similarity_metrics(seq_a, seq_b, lcs_len):
    total = len(seq_a) + len(seq_b)
    if total == 0:
        return 0.0, "No Code"
    similarity = (2 * lcs_len / total) * 100
    if similarity >= 75:
        verdict = "High Plagiarism Risk"
    elif similarity >= 45:
        verdict = "Moderate Similarity (Review)"
    else:
        verdict = "Low Similarity (Original)"
    return round(similarity, 2), verdict


# ---------------------------------------------------------
# 3. SAMPLE TEST CASES
# ---------------------------------------------------------
SAMPLES = {
    "Demo 1: Renamed Variables (Plagiarized)": (
        """# Calculate sum of list elements
def calculate_sum(numbers):
    total = 0
    for item in numbers:
        total = total + item
    return total""",
        """def get_total(arr):
    # loop through values
    ans = 0
    for x in arr:
        ans = ans + x
    return ans""",
    ),
    "Demo 2: Partial Match (Modified Logic)": (
        """def find_max(nums):
    best = nums[0]
    for n in nums:
        if n > best:
            best = n
    return best""",
        """def find_min(values):
    smallest = values[0]
    for v in values:
        if v < smallest:
            smallest = v
    print("Done")
    return smallest""",
    ),
    "Demo 3: Completely Different Code": (
        """def greet(name):
    print("Hello", name)""",
        """def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)""",
    ),
    "Custom Input": ("", ""),
}


# ---------------------------------------------------------
# 4. STREAMLIT UI
# ---------------------------------------------------------
st.title("CodeDNA: Intelligent Code Plagiarism & Structural Diff Engine")
st.caption("DAA Mini-Project • Token Normalization + Longest Common Subsequence (Dynamic Programming)")

selected_demo = st.selectbox("Select a sample test case:", list(SAMPLES.keys()))
default_a, default_b = SAMPLES[selected_demo]

col1, col2 = st.columns(2)
with col1:
    st.subheader("Submission A (Original)")
    file_a = st.file_uploader(
        "Upload file A (.py, .c, .cpp, .java, .txt)",
        type=["py", "c", "cpp", "java", "txt"],
        key="file_a",
    )
    if file_a is not None:
        code_a = file_a.read().decode("utf-8", errors="replace")
    else:
        code_a = st.text_area("Or paste Code A", value=default_a, height=200, key="text_a")

with col2:
    st.subheader("Submission B (Suspect)")
    file_b = st.file_uploader(
        "Upload file B (.py, .c, .cpp, .java, .txt)",
        type=["py", "c", "cpp", "java", "txt"],
        key="file_b",
    )
    if file_b is not None:
        code_b = file_b.read().decode("utf-8", errors="replace")
    else:
        code_b = st.text_area("Or paste Code B", value=default_b, height=200, key="text_b")

if st.button("Analyze CodeDNA", type="primary"):
    if not code_a.strip() or not code_b.strip():
        st.warning("Please provide code in both Submission A and Submission B.")
    else:
        tokens_a, map_a = tokenize_and_normalize(code_a)
        tokens_b, map_b = tokenize_and_normalize(code_b)

        lcs_len, lcs_tokens, dp_table = compute_lcs(tokens_a, tokens_b)
        similarity, verdict = get_similarity_metrics(tokens_a, tokens_b, lcs_len)

        st.markdown("---")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Structural Similarity", f"{similarity}%")
        m2.metric("LCS Matching Tokens", str(lcs_len))
        m3.metric("Tokens (A / B)", f"{len(tokens_a)} / {len(tokens_b)}")
        m4.metric("Verdict", verdict)

        if similarity >= 75:
            st.error(f"Result: {verdict} — Structural logic matches closely even if names/comments differ.")
        elif similarity >= 45:
            st.warning(f"Result: {verdict} — Partial structural overlap detected.")
        else:
            st.success(f"Result: {verdict} — Code structures appear largely independent.")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Structural Diff",
            "Normalized Tokens (CodeDNA)",
            "LCS Matched DNA",
            "DP Matrix Preview (DAA)",
        ])

        with tab1:
            st.write("**Line-by-Line Difference (Unified Diff):**")
            diff_lines = list(
                difflib.unified_diff(
                    code_a.splitlines(),
                    code_b.splitlines(),
                    fromfile="Submission A",
                    tofile="Submission B",
                    lineterm="",
                )
            )
            if diff_lines:
                st.code("\n".join(diff_lines), language="diff")
            else:
                st.info("Both submissions are character-for-character identical.")

        with tab2:
            c1, c2 = st.columns(2)
            with c1:
                st.write("**Code A Normalized DNA:**")
                st.code(" ".join(tokens_a), language="text")
                st.write("Identifier Map A:", map_a)
            with c2:
                st.write("**Code B Normalized DNA:**")
                st.code(" ".join(tokens_b), language="text")
                st.write("Identifier Map B:", map_b)

        with tab3:
            st.write("**Common Structural Sequence Found by LCS:**")
            st.code(" ".join(lcs_tokens) if lcs_tokens else "(No common tokens found)", language="text")

        with tab4:
            st.write("**Dynamic Programming Table Preview (first 15 × 15 tokens):**")
            max_r = min(len(tokens_a) + 1, 16)
            max_c = min(len(tokens_b) + 1, 16)

            row_labels = ["0: ∅"] + [f"{idx}: {tok}" for idx, tok in enumerate(tokens_a[: max_r - 1], 1)]
            col_labels = ["0: ∅"] + [f"{idx}: {tok}" for idx, tok in enumerate(tokens_b[: max_c - 1], 1)]
            preview_data = [row[:max_c] for row in dp_table[:max_r]]

            df = pd.DataFrame(preview_data, index=row_labels, columns=col_labels)
            st.dataframe(df)
            st.caption(
                f"Time Complexity: O(m × n) = O({len(tokens_a)} × {len(tokens_b)}) | "
                f"Space Complexity: O(m × n)"
            )