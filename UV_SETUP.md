# ⚡ Using UV for Ultra-Fast Setup

`uv` is a **10-100x faster** Python package installer than pip, written in Rust. Perfect for time-constrained assessments!

## 🚀 Why Use UV?

- **Speed**: Install packages in seconds instead of minutes
- **Reliability**: Better dependency resolution
- **Compatible**: Works with `requirements.txt` and `pyproject.toml`
- **Drop-in replacement**: Same commands as pip

## 📦 Installation

### On macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### On Windows
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### With pip (if above doesn't work)
```bash
pip install uv
```

### Verify Installation
```bash
uv --version
```

## 🎯 Quick Start with UV

### Option 1: Manual Setup
```bash
# 1. Clone/extract templates
cd rag-assessment-templates

# 2. Install dependencies (FAST!)
uv pip install -r requirements.txt

# 3. Setup .env
cp .env.template .env
# Edit .env and add OPENAI_API_KEY

# 4. Run
python app.py
```

### Option 2: With Virtual Environment
```bash
# Create venv
uv venv

# Activate (macOS/Linux)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

# Install
uv pip install -r requirements.txt

# Run
python app.py
```

### Option 3: One-Liner Setup
```bash
uv venv && source .venv/bin/activate && uv pip install -r requirements.txt && python app.py
```

## 📋 Common UV Commands

### Install Packages
```bash
# Install from requirements.txt
uv pip install -r requirements.txt

# Install single package
uv pip install langchain

# Install multiple packages
uv pip install langchain openai chromadb
```

### Sync Dependencies
```bash
# Faster than install (removes unused packages)
uv pip sync requirements.txt
```

### Upgrade Packages
```bash
# Upgrade all packages
uv pip install --upgrade -r requirements.txt

# Upgrade single package
uv pip install --upgrade langchain
```

### Virtual Environments
```bash
# Create venv
uv venv

# Create venv with specific Python version
uv venv --python 3.11

# Create venv with custom name
uv venv my-env
```

## ⏱️ Speed Comparison

For the RAG assessment dependencies (~20 packages):

| Tool | Time | Notes |
|------|------|-------|
| **uv** | ~10-15 seconds | ⚡ Blazing fast |
| pip | ~2-3 minutes | 🐌 Traditional |
| conda | ~5-10 minutes | 🐢 Slowest |

## 🎓 Assessment Day Strategy

### Before Test: Install UV
```bash
# Install uv on your machine
curl -LsSf https://astral.sh/uv/install.sh | sh

# Test it works
uv --version
```

### During Test: Lightning Setup
```bash
# 1. Clone your templates (30 seconds)
git clone <your-repo>
cd rag-assessment-templates

# 2. Install with uv (15 seconds!)
uv pip install -r requirements.txt

# 3. Setup API key (30 seconds)
cp .env.template .env
# Edit .env

# 4. You're ready in ~90 seconds total!
```

### Time Savings
- **Without uv**: ~5 minutes for pip install
- **With uv**: ~15 seconds for uv install
- **Saved**: ~4.5 minutes = 5% of your assessment time!

## 🔧 Troubleshooting

### "uv: command not found"
```bash
# Restart terminal after installation
# Or add to PATH manually:
export PATH="$HOME/.cargo/bin:$PATH"

# Then retry
uv --version
```

### UV not working in assessment environment?
```bash
# Fallback to pip
pip install -r requirements.txt

# Still fast enough for the assessment
```

### Package conflicts
```bash
# UV usually resolves better, but if issues:
uv pip install --force-reinstall -r requirements.txt
```

## 💡 Pro Tips

1. **Install uv TODAY** - Don't wait for assessment day
2. **Test it once** - Run through the setup with uv to verify
3. **Have pip as backup** - If their environment doesn't support uv
4. **Use venv** - Keeps assessment clean, won't affect system packages

## 🆚 UV vs PIP: Quick Reference

| Task | UV Command | PIP Command |
|------|-----------|-------------|
| Install from file | `uv pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Install package | `uv pip install langchain` | `pip install langchain` |
| Upgrade package | `uv pip install --upgrade langchain` | `pip install --upgrade langchain` |
| Create venv | `uv venv` | `python -m venv venv` |
| List installed | `uv pip list` | `pip list` |
| Freeze deps | `uv pip freeze` | `pip freeze` |

**Note**: All `uv pip` commands work exactly like `pip` commands!

## 📚 Learn More

- Official docs: https://github.com/astral-sh/uv
- Installation guide: https://astral.sh/uv

---

**Bottom line**: UV gives you a 4-5 minute head start in your assessment. Every second counts! ⚡
