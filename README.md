# 🚀 OpenAI Version - Setup Guide
# राजनेता सहायक चैटबॉट (OpenAI Powered)

## ⚡ Quick Start (5 मिनट में)

### Step 1: Install Dependencies
```bash
pip install streamlit openai
```

**या requirements file से:**
```bash
pip install -r requirements_openai.txt
```

### Step 2: Get OpenAI API Key

1. https://platform.openai.com पर जाएं
2. Sign in करें (या नया account बनाएं)
3. Settings → API Keys पर जाएं
4. "Create new secret key" पर क्लिक करें
5. Key को copy करें (sk-proj-... या sk-...)

**💡 Important:** API Key को सुरक्षित रखें!

### Step 3: Run Chatbot
```bash
streamlit run whatsapp_chatbot_openai.py
```

### Step 4: Enter API Key
- Browser में chatbot खुलेगा
- अपना OpenAI API Key paste करें
- "API Key सेट करें" बटन दबाएं
- चैट शुरू करें! 🎉

---

## 🎯 Features / विशेषताएं

### ✅ Real AI Responses
- GPT-4o-mini powered (fast & accurate)
- Natural Hindi conversation
- Context-aware replies
- Smart understanding

### ✅ Political Context
- Trained for politician's assistant role
- Government schemes knowledge
- Complaint handling
- Meeting scheduling
- Document assistance

### ✅ WhatsApp UI
- Professional WhatsApp-like interface
- User messages on right (green)
- Bot messages on left (white)
- Time stamps
- Mobile responsive

---

## 💰 Cost Information

**OpenAI Pricing (GPT-4o-mini):**
- Input: $0.150 per 1M tokens
- Output: $0.600 per 1M tokens

**Estimated Cost:**
- 1 conversation (~10 messages): ~$0.001-0.002
- 100 conversations: ~$0.10-0.20
- 1000 conversations: ~$1-2

**💡 Very affordable for daily use!**

---

## 🔧 Configuration

### Change AI Model

Edit line ~232 in `whatsapp_chatbot_openai.py`:

```python
model="gpt-4o-mini",  # Options:
# "gpt-4o-mini" - Fast, cheap (recommended)
# "gpt-4o" - More capable, faster
# "gpt-4-turbo" - Most powerful
# "gpt-3.5-turbo" - Cheapest option
```

### Adjust Response Length

```python
max_tokens=300,  # Increase for longer responses
```

### Customize Personality

Edit the `SYSTEM_PROMPT` variable to change:
- Tone (formal/casual)
- Language preference
- Specific knowledge areas
- Response style

---

## 🎨 Customization Examples

### Make it More Formal:
```python
SYSTEM_PROMPT = """आप एक अत्यंत औपचारिक सरकारी सहायक हैं..."""
```

### Add Specific Constituency Info:
```python
SYSTEM_PROMPT = """आप जयपुर संसदीय क्षेत्र के नेताजी के सहायक हैं।
स्थानीय मुद्दे:
- अमानीशाह नाला की सफाई
- जवाहर नगर में पानी की समस्या
..."""
```

### Multiple Languages:
```python
SYSTEM_PROMPT = """You are bilingual - respond in Hindi or English based on user's language..."""
```

---

## 📱 Demo Tips for Politician

### 1. Prepare Demo Scenarios:

**Scenario 1: Scheme Inquiry**
```
User: "पीएम किसान योजना के बारे में बताइए"
Bot: [Detailed explanation with eligibility, benefits, how to apply]
```

**Scenario 2: Complaint**
```
User: "मेरी कॉलोनी में 3 दिन से बिजली नहीं है"
Bot: [Empathetic response, asks for details, registers complaint]
```

**Scenario 3: Meeting Request**
```
User: "मुझे नेताजी से मिलना है"
Bot: [Asks purpose, availability, takes contact details]
```

### 2. Highlight Points:
✅ 24/7 availability  
✅ Instant AI responses  
✅ Natural Hindi conversation  
✅ Handles 1000s simultaneously  
✅ Learns and improves  
✅ Cost-effective (~₹100-200/month)  
✅ Professional interface  

### 3. Show Advanced Features:
- Context memory (remembers conversation)
- Multi-turn dialogue
- Emotional intelligence
- Specific scheme knowledge

---

## 🔐 Security Best Practices

### ✅ DO:
- Store API key securely
- Use environment variables in production
- Monitor API usage
- Set spending limits on OpenAI dashboard

### ❌ DON'T:
- Share API key publicly
- Commit API key to GitHub
- Use same key for multiple apps
- Leave API key in code

### Production Setup:
```python
# Instead of manual input, use environment variable
import os
api_key = os.getenv("OPENAI_API_KEY")
```

---

## 🚀 Deployment Options

### Option 1: Local Demo (Current)
```bash
streamlit run whatsapp_chatbot_openai.py
```
Perfect for: Presentations, testing

### Option 2: Streamlit Cloud (Free)
1. Push code to GitHub
2. Go to streamlit.io/cloud
3. Connect repository
4. Add API key in secrets
5. Deploy!

Perfect for: Public demo, sharing link

### Option 3: WhatsApp Integration
Use Twilio API to connect to real WhatsApp:
- Receive messages from WhatsApp
- Process with OpenAI
- Reply back to WhatsApp

Perfect for: Production use

---

## 🐛 Troubleshooting

### Problem: "API Key गलत है"
**Solution:**
- Check API key starts with `sk-`
- Verify key is active on platform.openai.com
- Check you have credits ($5 free for new accounts)

### Problem: "Quota समाप्त हो गया"
**Solution:**
- Add payment method on OpenAI
- Buy credits ($5-10 is enough for testing)

### Problem: Slow responses
**Solution:**
- Use `gpt-4o-mini` instead of `gpt-4`
- Reduce `max_tokens`
- Check internet connection

### Problem: Hindi not working properly
**Solution:**
- Model should handle Hindi well
- If issues, explicitly mention in system prompt:
  "Always respond in proper Hindi with correct Unicode"

---

## 📊 Comparison: OpenAI vs Ollama

| Feature | OpenAI | Ollama (Llama2) |
|---------|---------|-----------------|
| **Setup** | Easy (just API key) | Complex (install model) |
| **Cost** | ~$1-2/1000 chats | Free |
| **Quality** | Excellent | Good |
| **Speed** | Fast | Medium-Slow |
| **Hindi** | Excellent | Good |
| **Internet** | Required | Not required |
| **Best For** | Production, demos | Privacy, offline |

**Recommendation:** Use OpenAI for demo and initial deployment!

---

## 🎯 Next Steps After Demo

1. **If Politician Approves:**
   - Set up dedicated OpenAI account
   - Add payment method
   - Customize system prompt for their constituency
   - Add real contact/office information

2. **Phase 2 - WhatsApp Integration:**
   - Get Twilio account
   - Connect WhatsApp Business API
   - Deploy on cloud server
   - Test with real users

3. **Phase 3 - Database:**
   - Store complaints in database
   - Track meeting requests
   - Generate reports
   - Analytics dashboard

---

## 📞 Support Commands

### Test if API key is working:
```python
from openai import OpenAI
client = OpenAI(api_key="your-key-here")
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "नमस्ते"}]
)
print(response.choices[0].message.content)
```

### Check API usage:
Go to: https://platform.openai.com/usage

---

## 💡 Pro Tips

1. **Start with gpt-4o-mini** - It's 10x cheaper and good enough
2. **Monitor usage** - Set budget alerts on OpenAI
3. **Save conversations** - For improving system prompt
4. **Test thoroughly** - Try edge cases before demo
5. **Have backup** - Keep demo version ready

---

## 🎬 Ready for Demo!

**Your demo checklist:**
- [x] OpenAI API key ready
- [x] Streamlit installed
- [x] Code running locally
- [x] Sample questions prepared
- [x] Internet connection working
- [x] Browser tested

**Run command:**
```bash
streamlit run whatsapp_chatbot_openai.py
```

**Show politician:**
1. Enter API key (once)
2. Chat naturally in Hindi
3. Show different scenarios
4. Explain benefits
5. Discuss next steps

---

**भारत माता की जय! 🇮🇳**
**Good luck with your demo! 🚀**
