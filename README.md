# 🤖 Generative AI Chatbot with Persistent Multi-Chat Memory

A Generative AI-powered personal assistant developed using Python, Streamlit, Groq LLM API, SQLite, ChromaDB, and Google Gemini embeddings.

The application supports multiple independent conversations, persistent chat history, long-term user memory, and document-based question answering using Retrieval-Augmented Generation (RAG).

## 🚀 Features

- 🤖 AI-powered responses using Groq LLM API
- 💬 Multiple independent conversations
- 📝 Persistent conversation history using SQLite
- 🧠 Short-term conversation memory
- 💾 Long-term user memory using ChromaDB
- 🔍 Semantic memory retrieval using Gemini embeddings
- 📚 Document-based question answering using RAG
- 📄 PDF and TXT document uploads
- 🧩 Automatic extraction of important user information
- 🔄 Conversation switching and continuation
- 🗑️ Conversation deletion
- 🎨 Interactive Streamlit chatbot interface
- ⚠️ Basic API and database error handling

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend development |
| Streamlit | Chatbot user interface |
| Groq API | LLM response generation |
| SQLite | Persistent conversation storage |
| ChromaDB | Vector database |
| Google Gemini API | Text embeddings |
| RAG | Document-based information retrieval |
| PyPDF | PDF text extraction |
| Jupyter Notebook | Development and testing |

## 🧠 Memory Architecture

The chatbot uses three separate information sources.

### 1. Conversation History

SQLite stores messages separately for each conversation.

This allows users to switch between conversations and continue previous chats.

### 2. Long-Term User Memory

Important information such as names, interests, preferences, and learning goals is extracted using an LLM.

Gemini embeddings convert these memories into vectors, which are stored in ChromaDB.

Relevant memories can be retrieved across conversations.

### 3. Document Knowledge

Uploaded PDF and TXT documents are processed through a RAG pipeline:

1. Extract document text.
2. Split text into overlapping chunks.
3. Generate embeddings using Gemini.
4. Store chunks in ChromaDB.
5. Retrieve relevant chunks using semantic similarity.
6. Provide retrieved information to the Groq LLM.

## 📂 Project Structure

```text
Generative AI Chatbot/
│
├── app.py
├── chatbot_engine.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── db.py
│
├── memory/
│   ├── long_term_memory.py
│   └── memory_extractor.py
│
├── rag/
│   ├── document_loader.py
│   ├── text_chunker.py
│   └── vector_store.py
│
├── notebooks/
│   └── chatbot_testing.ipynb
│
└── sample_documents/
    └── ai_notes.txt
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

```bash
cd YOUR_REPOSITORY
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Never commit API keys to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## 💡 Example Usage

### Multiple Conversations

Create separate conversations for different topics and continue them later.

### Long-Term Memory

**Conversation 1**

User: My name is Aleena, and I'm learning Data Science.

**Conversation 2**

User: What is my name?

AI: Your name is Aleena.

### Document RAG

Upload a PDF or TXT document containing information about Machine Learning.

User: What is Machine Learning according to my document?

AI: Machine Learning is a subset of Artificial Intelligence that enables computers to learn patterns from data.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded from Git.
- Local databases and vector storage are excluded from Git.
- Uploaded documents should not contain confidential information.

## 🔮 Future Improvements

- Improved semantic relevance filtering
- Memory editing and deletion
- Better duplicate-memory detection
- Conversation-specific document selection
- More robust document-grounded answers
- Authentication and multi-user support
- Cloud deployment

## 👩‍💻 Project Purpose

This project demonstrates practical experience with:

- Generative AI
- Large Language Models
- Prompt Engineering
- Retrieval-Augmented Generation
- Vector Databases
- Embeddings
- Persistent Memory
- Python Backend Development
- Streamlit Application Development

## 📌 Project Status

Functional prototype with persistent conversations, long-term memory, document RAG, and a Streamlit interface. Additional improvements are planned for memory management, document isolation, and error handling.