# Bazaar@IITGN - The Community Exchange

A Progressive Web Application (PWA) serving as the official peer-to-peer marketplace for the IITGN community.

## Project Structure

- `frontend/` - Next.js application (React, TypeScript, Tailwind CSS)
- `backend/` - Node.js/Express API server with MongoDB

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
npm install
npm start
```

### Database
Optional: Set up MongoDB and add MONGODB_URI to backend/.env

## Checkpoint 1
- Basic Frontend: Simple landing page
- Basic Backend: Express server with health check
- Git Repo: Initialized
- Database Connection: Optional (commented out)

## Tech Stack
- Frontend: Next.js, React, TypeScript, Tailwind CSS
- Backend: Node.js, Express.js
- Database: MongoDB (Mongoose)
- Real-time: (Future) Socket.io
- Storage: (Future) Cloudinary/AWS S3