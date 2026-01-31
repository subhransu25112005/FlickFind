🎬 FlickFind

FlickFind is a modern, interactive movie discovery web app that helps users find their next favorite movie using real-time data from TMDB.
It offers genre-based filtering, intelligent sorting, pagination, and a cinematic UI with animated gradients.

Discover. Decide. Watch.

🚀 Live Preview

(Optional – add later when deployed)
https://your-app-link-here

🧠 Problem Statement

Choosing a movie often takes longer than watching one.
With thousands of options across genres and platforms, users need a fast, intuitive, and smart way to discover movies that match their mood.

💡 Solution

FlickFind solves this by providing:

Real-time movie data

Simple genre & sorting controls

A visually engaging, cinematic UI

Fast, reliable recommendations with fallback handling

✨ Key Features

🎭 Genre-based filtering (Action, Comedy, Documentary, etc.)

🔃 Sort movies by

Popularity

User Rating

Release Date

📄 Pagination for browsing large result sets

🌐 Live TMDB API integration

🧠 Smart fallback logic to avoid empty results

⚡ Caching & retry mechanism for API stability

🎨 Cinematic UI

Gradient logo

Glowing animated frame

Dark movie-themed layout

🛠️ Tech Stack
Category	Technology
Frontend	Streamlit
Backend	Python
API	TMDB (The Movie Database)
Styling	HTML + CSS (embedded in Streamlit)
Networking	Requests
Environment	python-dotenv
📁 Project Structure
flickfind/
│
├── app.py              # Main Streamlit application
├── tmdb_api.py         # TMDB API logic (safe requests, retries, fallback)
├── config.py           # Environment & API configuration
├── requirements.txt    # Project dependencies
├── .env                # API key (not committed)
├── .gitignore
└── README.md

🔑 API Setup (TMDB)
Step 1: Create a TMDB Account

Sign up on TMDB

Go to Settings → API

Apply for a Developer API Key

Step 2: Create .env File
TMDB_API_KEY=your_tmdb_api_key_here


⚠️ Never push your API key to GitHub.

⚙️ Installation & Setup
Step 1: Clone the Repository
git clone https://github.com/your-username/flickfind.git
cd flickfind

Step 2: Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Run the App
streamlit run app.py


Open in browser:

http://localhost:8501


🧩 How It Works (Architecture Overview)

User selects genre, sort option, and page

Streamlit updates session state

API request is sent to TMDB

Results are cached for performance

If API fails → fallback logic triggers

Movies are rendered as responsive cards

🛡️ Error Handling & Stability

Automatic retry on network failure

Fallback sorting if TMDB returns empty results

Caching to reduce API rate limits

App never crashes due to API issues

This makes FlickFind production-ready, not just a demo.

🎯 Future Enhancements

🔍 Movie search by title

🎯 Similar movie recommendations

❤️ Favorites & watchlist

🌐 Online deployment

👤 User profiles

📊 Recommendation analytics

📌 Why This Project Matters

Demonstrates real API integration

Shows UI/UX thinking

Handles real-world network issues

Uses industry-style defensive coding

Perfect for:

Internships

Hackathons

Portfolio

Open-source learning

📄 License

This project is open-source and available for educational use.

👨‍💻 Author

Subhranshu Nanda
2nd-year Computer Science student
Passionate about full-stack development, APIs, and UI design.

⭐ Support

If you like this project:

⭐ Star the repository

🍴 Fork it

🧠 Improve it

💬 Share feedback