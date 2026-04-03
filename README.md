# Bazaar@IITGN - The Community Exchange

A Progressive Web Application (PWA) serving as the official peer-to-peer marketplace for the IITGN community.

## Project Structure

- `frontend/` - Next.js application (React, TypeScript, Tailwind CSS)
- `backend/` - Django REST API server with SQLite database
- `backend/bazaar_backend/` - Django project settings
- `backend/api/` - API app with endpoints

## Setup

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
# Install Python packages (if not already)
pip install django djangorestframework django-cors-headers
# Run migrations
python manage.py migrate
# Start server
python manage.py runserver
```

### Database
SQLite is used by default (no additional setup needed for Checkpoint 1).

## Checkpoint 1
- Basic Frontend: Enhanced landing page with navigation, search, categories, and sample listings
- Basic Backend: Django REST API with health check
- Git Repo: Initialized
- Database Connection: SQLite (built-in)

## Tech Stack
- Frontend: Next.js, React, TypeScript, Tailwind CSS
- Backend: Django, Django REST Framework
- Database: SQLite (default), PostgreSQL (future)
- Real-time: (Future) Django Channels
- Storage: (Future) Cloudinary/AWS S3