# BucksBoss - Professional Fintech Application

BucksBoss is a modern, premium financial tracking and personal finance management web application. It helps individuals track savings, budgets, investments, and risk profiles with data-driven insights.

## Tech Stack

- **Frontend**: React (Vite, Tailwind CSS, Recharts)
- **Backend**: Python FastAPI
- **Database**: MongoDB
- **Authentication**: JWT-based auth
- **Icons**: React Icons (Lucide/Heroicons)

## Project Structure

- `frontend/`: React application with Vite and Tailwind CSS.
- `backend/`: FastAPI server with MongoDB integration.

## Getting Started

### Backend Setup

1. Navigate to the `backend` directory.
2. Create a virtual environment: `python -m venv venv`.
3. Activate the virtual environment: `.\venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Unix).
4. Install dependencies: `pip install -r requirements.txt`.
5. Run the server: `uvicorn app.main:app --reload`.

### Frontend Setup

1. Navigate to the `frontend` directory.
2. Install dependencies: `npm install`.
3. Run the development server: `npm run dev`.

### Database Seeding

1. Ensure the backend environment is active.
2. Run the seed script: `python seed.py`.

## Features

- Smart Financial Dashboard
- Savings Goal Tracker
- Budget Planning and Monitoring
- Investment Portfolio Management
- Risk Profile Analysis
- Comprehensive Financial Reports
