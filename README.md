# **🧠 2nd-Brain: Multi-Agent Deterministic Graph-RAG**

A stateful, autonomous "LLM Wiki" powered by a multi-agent CLI architecture.

This project transforms unstructured data (PDFs, web clips, chat logs) into an immutable JSON Knowledge Graph and a beautiful, human-readable Obsidian Markdown vault. It moves beyond standard "stateless RAG" by aggressively enforcing **stateful compilation, knowledge lifecycles, and deterministic retrieval**.

## **📖 The Philosophy**

Traditional Retrieval-Augmented Generation (RAG) is stateless—it searches raw documents every time you ask a question, akin to an assistant running to the library and forgetting everything immediately after.

**2nd-Brain** acts as a diligent scholar. It reads the library *once*, extracts absolute facts, manages conflicts, and compiles a permanently updating Wikipedia of your data.

This project is a practical synthesis of two major AI architectures introduced in April 2026:

1. **Andrej Karpathy's "LLM Wiki":** The concept of compilation over retrieval, using an LLM to build and maintain a structured directory of Markdown files for an Obsidian frontend.  
2. **Machine Learning Mastery's "Deterministic 3-Tiered Graph-RAG":** The framework that prevents the LLM from "hallucination loops" by anchoring the generative wiki to a deterministic, JSON-based QuadStore.

## **🏛️ System Architecture: The 3 Tiers**

To ensure facts don't drift into hallucinations, information is strictly categorized into three tiers:

* **Tier 1: The Deterministic Graph (graph/quadstore.json)**  
  * The absolute source of truth. Data is stored as semantic Quads (Subject, Predicate, Object, Context). This layer enforces confidence scoring and supersession (newer facts override older ones).  
* **Tier 2: The Structured Wiki (wiki/)**  
  * The human interface. Generative Markdown files featuring strict YAML frontmatter, narrative summaries, and dense Obsidian-style \[\[backlinking\]\].  
* **Tier 3: The Raw Archive (raw/ & archive/)**  
  * The original source files (converted to markdown). Queried only as a vector-fallback when Tiers 1 and 2 are silent.

## **🤖 The Multi-Agent Team**

To bypass the context-window limitations of processing thousands of files, this system relies on a native **Agentic Swarm** (built for tools like Gemini CLI or Claude Code). The Main Orchestrator handles the file loop, while specialized subagents do the heavy lifting in isolated memory contexts.

| Agent | Role | Capabilities |
| :---- | :---- | :---- |
| 🎼 **Orchestrator** | Dispatcher | Manages the raw/ file loop. Hands files off to subagents. |
| 🌾 **@harvester** | Ingestion | Uses Chain-of-Thought to extract Entities and JSON Quads. |
| ✍️ **@scribe** | Compilation | Evaluates knowledge lifecycles, writes to the Tier 1 Graph and Tier 2 Wiki. |
| 🧹 **@librarian** | Syntax Maint. | Fixes broken links, builds INDEX.md, flags decaying knowledge. |
| 🧠 **@curator** | Semantic Maint. | Deletes generic AI fluff, merges overlapping concepts, splits complex files. |
| 🔍 **@router** | Q\&A Retrieval | Uses ReACT to answer questions strictly routing from T1 \-\> T2 \-\> T3. |

## **📂 Directory Structure**

2nd-brain/  
├── .gemini/                     \# Local agent definitions  
│   └── agents/  
│       ├── curator.md  
│       ├── harvester.md  
│       ├── librarian.md  
│       ├── router.md  
│       └── scribe.md  
├── archive/                     \# Successfully processed raw files  
├── graph/  
│   └── quadstore.json           \# Tier 1: Absolute facts Knowledge Graph  
├── prompts/                     \# (Deprecated \- migrated to .gemini/agents)  
├── raw/                         \# Drop unprocessed .md files here  
├── scripts/  
│   └── file\_to\_markdown.py      \# Utility to convert binaries (PDF/HTML) to MD  
├── staging/                     \# Temp JSON payloads from the Harvester  
├── wiki/                        \# Tier 2: The Obsidian Vault  
│   ├── Concepts/  
│   ├── Entities/  
│   └── INDEX.md                 \# Map of Content  
├── GEMINI\_INSTRUCTIONS.md       \# Master orchestrator prompt  
└── README.md

## **🚀 Getting Started**

### **1\. Prerequisites**

* **Python Environment:** Managed via uv.  
* **Agentic CLI:** A system like Gemini CLI (npm install \-g @google/generative-ai-cli or equivalent native CLI) capable of file-system operations and subagent delegation.  
* **Frontend:** [Obsidian](https://obsidian.md/) (Optional but highly recommended to open the wiki/ folder).

### **2\. Installation**

Clone the repository and initialize the virtual environment:

git clone \[https://github.com/yourusername/2nd-brain.git\](https://github.com/yourusername/2nd-brain.git)  
cd 2nd-brain

\# Initialize uv and python environment  
uv venv  
source .venv/bin/activate  \# Or .venv\\Scripts\\activate on Windows

### **3\. Usage**

1. Drop your text, transcripts, or notes into the raw/ directory (if using binary files like PDFs, run them through scripts/file\_to\_markdown.py first).  
2. Start your Agentic CLI in the root directory.  
3. Trigger the autonomous pipeline:  
   \> @GEMINI\_INSTRUCTIONS.md Please process the raw folder.

4. Watch the swarm autonomously harvest, compile, and archive your data.  
5. Open the wiki/ folder in Obsidian to view the results.

### **4\. Maintenance Commands**

To maintain the health of your vault over time, use the CLI to trigger semantic or structural cleanups:

* \> @GEMINI\_INSTRUCTIONS.md Please clean up the wiki structurally. (Triggers Librarian)  
* \> @GEMINI\_INSTRUCTIONS.md Please ask the curator to review the Concepts folder. (Triggers Curator)

## **📚 References & Inspiration**

* **Andrej Karpathy:** ["LLM Wiki" Concept & Idea File](https://twitter.com/karpathy) (April 2026).  
* **Machine Learning Mastery:** *Beyond Vector Search: Building a Deterministic 3-Tiered Graph-RAG System* (April 11, 2026).