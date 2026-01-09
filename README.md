fact-checker/
│
├── 📁 app/
│   ├── __init__.py
│   ├── 📁 routes/
│   │   ├── __init__.py
│   │   ├── api.py
│   │   └── views.py
│   ├── 📁 services/
│   │   ├── __init__.py
│   │   ├── extractor.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── groq_service.py
│   │   ├── analyzer.py
│   │   └── pipeline.py
│   ├── 📁 models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── 📁 utils/
│       ├── __init__.py
│       └── helpers.py
│
├── 📁 static/
│   ├── 📁 css/
│   │   └── style.css
│   ├── 📁 js/
│   │   └── app.js
│   └── 📁 images/
│       └── logo.svg
│
├── 📁 templates/
│   ├── base.html
│   ├── index.html
│   ├── results.html
│   └── components/
│       ├── navbar.html
│       ├── footer.html
│       └── loading.html
│
├── 📁 tests/
│   ├── __init__.py
│   ├── test_extractor.py
│   └── test_analyzer.py
│
├── .env.example
├── .gitignore
├── config.py
├── requirements.txt
├── run.py
└── README.md