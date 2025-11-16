[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=20416479)


# NoteTaker - AI-powered Smart Note Management App



A modern, responsive smart note-taking app supporting basic note management, AI translation, AI content generation, and AI writing check features. Uses a cloud database and is deployed on the Vercel cloud platform.



## 🌟 Key Features

- **Add/Edit/Delete Notes**: Full CRUD for notes with auto-save
- **AI Translation**: One-click translation of note content, multi-language support
- **AI Content Generation**: Generate high-quality content based on keywords, assist your writing
- **AI Writing Check**: Smartly check and optimize your note's grammar and style (extensible)
- **Search Notes**: Real-time search by title and content
- **Responsive Design**: Works on desktop and mobile
- **Modern UI**: Gradient backgrounds, glassmorphism, smooth animations
- **Cloud Database**: Supabase/Postgres for persistent, online data
- **Cloud Deployment**: Deployed on Vercel for instant access



## 🚀 Live Demo

The app is deployed and available at: **https://note-taking-app-xingyongyunbusi-mys.vercel.app/**

## 🛠 Technology Stack

### Frontend
- **HTML5**: Semantic markup structure
- **CSS3**: Modern styling with gradients, animations, and responsive design
- **JavaScript (ES6+)**: Interactive functionality and API communication



### Backend
- **Python Flask**: API backend framework
- **SQLAlchemy**: ORM for database operations
- **Flask-CORS**: Cross-origin support
- **OpenAI API**: AI content generation/translation/check

### Database
- **Supabase/Postgres**: Cloud database (local SQLite supported for development)

## 📁 Project Structure

```
notetaking-app/
├── src/
│   ├── models/
│   │   ├── user.py          # User model (template)
│   │   └── note.py          # Note model with database schema
│   ├── routes/
│   │   ├── user.py          # User API routes (template)
│   │   └── note.py          # Note API endpoints
│   ├── static/
│   │   ├── index.html       # Frontend page
│   │   └── favicon.ico      # App icon
│   ├── database/
│   │   └── app.db           # SQLite database for local dev
│   ├── ai_function.py       # AI features (generation/translation/check)
│   ├── llm.py               # LLM model call wrapper
│   └── main.py              # Flask app entry point
├── venv/                    # Python virtual environment
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Local Development Setup

### Prerequisites
- Python 3.11+
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**
   ```bash
   source venv/bin/activate
   ```

   Remark: On Windows, use `venv\Scripts\activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python src/main.py
   ```

5. **Access the application**
   - Open your browser and go to `http://localhost:5001`

## 📡 API Endpoints



### Notes API
- `GET /api/notes` - Get all notes
- `POST /api/notes` - Create a new note
- `GET /api/notes/<id>` - Get a specific note
- `PUT /api/notes/<id>` - Update a note
- `DELETE /api/notes/<id>` - Delete a note
- `GET /api/notes/search?q=<query>` - Search notes

### AI APIs
- `POST /api/translate` - AI translation for note content
- `POST /api/ai-generate` - AI content generation by keyword
   - Request: `{ "keyword": "xxx" }`
   - Response: `{ "content": "AI generated content..." }`

### Request/Response Format
```json
{
  "id": 1,
  "title": "My Note Title",
  "content": "Note content here...",
  "created_at": "2025-09-03T11:26:38.123456",
  "updated_at": "2025-09-03T11:27:30.654321"
}
```

## 🎨 User Interface Features

### Sidebar
- **Search Box**: Real-time search through note titles and content
- **New Note Button**: Create new notes instantly
- **Notes List**: Scrollable list of all notes with previews
- **Note Previews**: Show title, content preview, and last modified date



### Editor Panel
- **Title Input**: Edit note title
- **Content Area**: Supports AI generation, translation, and check
- **AI Assist Button**: One-click generate/translate/check
- **Save/Delete Buttons**: Manual save and delete
- **Real-time Updates**: All changes reflected instantly

### Design Elements
- **Gradient Background**: Beautiful purple gradient backdrop
- **Glass Morphism**: Semi-transparent panels with backdrop blur
- **Smooth Animations**: Hover effects and transitions
- **Responsive Layout**: Adapts to different screen sizes
- **Modern Typography**: Clean, readable font stack

## 🔒 Database Schema



### Notes Table (Postgres/Supabase)
```sql
CREATE TABLE note (
   id SERIAL PRIMARY KEY,
   title VARCHAR(200) NOT NULL,
   content TEXT NOT NULL,
   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
   updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```



## 🚀 Deployment & Cloud

- One-click deployment on Vercel cloud platform, automated online
- Online Supabase/Postgres cloud database for persistent, multi-device data
- CORS support for secure external API calls
- Production-ready Flask config, accessible from the internet

## 🔧 Configuration

### Environment Variables
- `FLASK_ENV`: Set to `development` for debug mode
- `SECRET_KEY`: Flask secret key for sessions



### Database Configuration
- Cloud database: Supabase/Postgres (recommended for production)
- Local development: SQLite (auto table creation, zero config)
- Unified SQLAlchemy ORM

## 📱 Browser Compatibility

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues or questions:
1. Check the browser console for error messages
2. Verify the Flask server is running
3. Ensure all dependencies are installed
4. Check network connectivity for the deployed version



## 🎯 Future Enhancements

- User authentication and multi-user collaboration
- Note categories and tag system
- Rich text editing and formatting
- File/image attachments
- Export (PDF/Markdown)
- Dark/light theme toggle
- Offline support
- Note sharing and collaboration

---

---

---

**Built with ❤️ using Flask, Supabase/Postgres, OpenAI, and modern web technologies**

