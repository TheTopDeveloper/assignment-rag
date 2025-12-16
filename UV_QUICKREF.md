# ⚡ UV Quick Reference Card

One-page cheat sheet for using `uv` in your RAG assessment.

---

## 🚀 INSTALLATION (Do This BEFORE Assessment)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verify
uv --version
```

---

## 📦 ASSESSMENT DAY COMMANDS

### Setup (90 seconds total!)
```bash
# 1. Clone templates
git clone <your-repo>
cd rag-assessment-templates

# 2. Install dependencies (15 seconds!)
uv pip install -r requirements.txt

# 3. Setup API key
cp .env.template .env
# Edit .env: OPENAI_API_KEY=your_key

# 4. Run
python app.py
```

### With Virtual Environment
```bash
uv venv && source .venv/bin/activate && uv pip install -r requirements.txt
```

---

## 💊 COMMON COMMANDS

```bash
# Install from requirements.txt
uv pip install -r requirements.txt

# Install single package
uv pip install langchain

# Install multiple
uv pip install langchain openai chromadb

# Upgrade package
uv pip install --upgrade langchain

# List installed
uv pip list

# Create venv
uv venv
```

---

## 🔥 SPEED COMPARISON

| Task | UV | PIP |
|------|-----|-----|
| Install all deps | **15 sec** | 2-3 min |
| Install 1 package | **2 sec** | 10-20 sec |

**Time saved: ~4.5 minutes = 5% of your 90-minute assessment!**

---

## 🆘 IF UV DOESN'T WORK

**Fallback to pip:**
```bash
pip install -r requirements.txt
```

Still works fine, just a bit slower.

---

## ✅ WHY UV?

- ⚡ 10-100x faster than pip
- 🔒 Better dependency resolution
- 🎯 Same commands as pip
- ✨ Zero learning curve

---

**Print this card or keep it open during your assessment!**
