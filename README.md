# CodeAlpha_SocialMediaPlatform

**Connectly** is a mini social media web app built with Django for the CodeAlpha Full Stack Development Internship (Task 2).

## Features

- User registration, login and logout
- User profiles with bio and profile photo
- Create posts with optional images
- Like and unlike posts
- Comment on posts
- Follow and unfollow users
- Personalised home feed (your posts and posts from people you follow)
- Explore page with all posts
- "People to follow" suggestions
- Responsive layout with a mobile tab bar
- Admin panel to manage users, posts and comments
- Edit and delete your own posts, and moderate comments on them
- Search for people and posts
- Notifications for likes, comments and new followers

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript (Django templates) |
| Backend | Python, Django |
| Database | SQLite |
| Image handling | Pillow |

## Project Structure

```
CodeAlpha_SocialMediaPlatform/
├── config/       # settings and root URLs
├── accounts/     # registration, login, profiles, follow system
├── posts/        # posts, comments, likes
├── templates/    # HTML templates
├── static/       # CSS
├── manage.py
└── requirements.txt
```

## Getting Started

1. Clone the repository
   ```bash
   git clone https://github.com/aritrochatterjee2006/CodeAlpha_SocialMediaPlatform.git
   cd CodeAlpha_SocialMediaPlatform
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Set up the database and an admin user
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Run the server
   ```bash
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/

## Future Improvements

- Real-time updates with WebSockets

## Author

**Aritro Chatterjee**
B.Tech CST, Institute of Engineering and Management (IEM) Newtown
GitHub: [@aritrochatterjee2006](https://github.com/aritrochatterjee2006)