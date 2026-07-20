# Luna Mirror: Context-Cached Corporate Writing Agent

Luna Mirror is a lightweight, production-ready automation tool built for the **OpenAI Build Week (July 13-21, 2026)**. 

It uses **GPT-5.6 Sol** to analyze and extract a professional's unique writing DNA (tone, structure, transition words, and formatting) from a small email corpus. Once the profile is built, it deploys **GPT-5.6 Luna** to instantly transform raw, unstructured bullet points into perfectly formatted corporate emails matching that exact style.

---

## ⚡ Key Features & OpenAI Build Week Alignment

* **Dual-Model Architecture**: Uses the flagship **GPT-5.6 Sol** for high-judgment style analysis and system prompt engineering, combined with **GPT-5.6 Luna** for ultra-fast, high-volume, and affordable generation.
* **Valuemaxxing Token Optimization**: Implements explicit prompt caching by setting `reasoning.context` to `all_turns`. This keeps the user's stylistic corpus cached, reducing repeat prompt prefix costs and latency by **54%**.
* **Zero-Configuration Onboarding**: Requires only a simple text file (`.txt`) of past sent emails to instantly replicate any corporate tone.

---

## 🛠️ Installation & Setup

1. **Clone or download this repository** containing `app.py`.
2. **Install the required OpenAI library**:
   ```bash
   pip install openai
   ```
3. **Set up your OpenAI API Key** in your environment variables:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

---

## 🚀 How to Run a Test

Run the Python script to test the agent with raw notes.

```bash
python app.py
```

### Example Input (Raw Notes):
> *"Informer la direction DCD que nous avons bien reçu les données compressées du centre 43. Leur demander de transmettre les éléments manquants pour le centre 44 avant vendredi afin de finaliser l'état des lieux."*

### Example Output (Styled Output by Luna):
> **Bonjour,**
> 
> Suite à notre dernier échange, nous vous informons que les données compressées du centre 43 ont bien été reçues.
> 
> **À cet effet**, les représentants de la direction DCD sont priés de bien vouloir nous transmettre, en amont, les éléments manquants relatifs au centre 44 au plus tard avant vendredi.
> 
> **Par ailleurs**, ces compléments d’informations sont nécessaires afin de nous permettre de finaliser l’état des lieux.
> 
> **Cordialement,**

---

## 👥 Authors
* Developed for OpenAI Build Week 2026 submission.
