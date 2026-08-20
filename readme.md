<h1>Build a RAG in 10 minutes with Python, ChromaDB and OpenAI</h1>

<h2>Watch the full tutorial on my udemy course</h2>

<h2>Prerequisites</h2>

<h2>Installation</h2>
<h3>1. Clone the repository:</h3>

```
git clone https://github.com/ravinair45/teachmeai.git
cd teachmeai
```

<h3>2. Create a virtual environment</h3>

```
python -m venv teachme
```

<h3>3. Activate the virtual environment</h3>

```
teachme\Scripts\Activate
(or on Mac): source teachme/bin/activate
```

<h3>4. Install libraries</h3>

```
pip install -r requirements.txt
```

<h2>Executing the scripts</h2>

- Open a terminal in VS Code

- Execute the following command:

Open fastapi server
=====================
from project root run this command: 
```
uvicorn backend.app:app --reload
```

open ui as server
======================
inside frontend folder
```
python -m http.server 5500
```
