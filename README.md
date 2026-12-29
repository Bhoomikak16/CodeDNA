# 🧬 CodeDNA – Intelligent Code Plagiarism & Structural Diff Engine

### An Intelligent Approach to Code Similarity Detection and Structural Comparison

---

## 📌 1. Project Overview

CodeDNA is a Python-based application designed to identify similarities between source code submissions and analyze structural differences.

Traditional plagiarism detection systems often focus on direct text matching. However, source code can be modified through variable renaming, formatting changes, and rearrangement while retaining similar logic.

CodeDNA aims to provide a more meaningful approach to code comparison by examining similarities and differences between submitted programs.

The application provides an interactive interface using Streamlit.

## 🎯 2. Problem Statement

Traditional code plagiarism detection methods primarily depend on textual similarity. These approaches may fail to identify similarities when users modify variable names, formatting, or code presentation without significantly changing the underlying logic.

Therefore, an approach that supports code similarity analysis and structural comparison is useful for identifying potentially similar code submissions.

## 🎯 3. Project Objectives

- Identify similarities between source code submissions.
- Analyze structural differences between programs.
- Reduce dependence on simple text-based comparison.
- Highlight differences between submitted code.
- Provide an interactive interface for code analysis.
- Support more meaningful examination of code similarities.

## ✨ 4. Key Features

- **Code Comparison:** Compare source code submissions.
- **Similarity Analysis:** Examine similarities between code submissions.
- **Structural Diff:** Identify differences in code structure.
- **Interactive Interface:** Use a Streamlit-based interface.
- **Python-Based Implementation:** Built using Python and supporting libraries.

*Note: The exact detection capabilities depend on the implemented comparison algorithms.*

## ⚙️ 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Requirements.txt | Dependency management |
| Python Libraries | Code analysis and comparison |

## 🏗️ 6. Project Architecture

The general application workflow is:

```text
       User
         |
         v
  Streamlit Interface
         |
         v
   Code Submission
         |
         v
  Code Processing
         |
         v
 Similarity Analysis
         |
         v
 Structural Comparison
         |
         v
   Results Display
```

## 🔄 7. Working Methodology

1. **Input:** The user provides source code submissions through the application.
2. **Processing:** The application processes the submitted code.
3. **Comparison:** The submitted programs are compared using the implemented analysis techniques.
4. **Analysis:** Similarities and structural differences are examined.
5. **Output:** The application presents the comparison results through its interface.

## 💻 8. Installation and Setup

Follow these instructions to run CodeDNA on your local machine.

### Prerequisites

- Python installed on your system.
- pip package manager.
- Git (optional, for cloning the repository).

### Step 1: Clone the Repository

```bash
git clone https://github.com/Bhoomikak16/CodeDNA.git
```

### Step 2: Navigate to the Project Directory

```bash
cd CodeDNA
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```powershell
venv\Scripts\activate
```

### Step 5: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser. If it does not open automatically, use the local URL displayed in your terminal.

## 📂 9. Project Structure

```text
CodeDNA/
│
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 10. Future Enhancements

- Support for multiple programming languages.
- Advanced structural similarity analysis.
- Improved detection of modified or rearranged code.
- Enhanced visualization of code differences.
- Improved reporting and analysis features.
- Support for larger code submissions.

## 🎓 11. Applications

- Academic programming assignments.
- Educational institutions.
- Programming assessment environments.
- Code similarity analysis.
- Software development learning environments.

## 👩‍💻 12. Developer

**Bhoomika K**

M.Tech – Computer Science and Engineering

GitHub: [Bhoomikak16](https://github.com/Bhoomikak16)

Project Repository: [CodeDNA](https://github.com/Bhoomikak16/CodeDNA)

---

## 📜 13. License

This project is developed for academic and educational purposes.

---

**CodeDNA – Making Code Similarity Analysis More Meaningful.**
