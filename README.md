# Akounto SaaS Application

## Overview
A comprehensive accounting and inventory management system with admin, vendor, and client panels.

## Structure
- backend/: Django REST API backend
- mobile/: React Native mobile app for clients
- database/: Database scripts
- docs/: Documentation

## Backend Setup
1. Navigate to backend/
2. Activate virtual environment: .venv\Scripts\activate (Windows)
3. Run migrations: python manage.py migrate
4. Run server: python manage.py runserver

## API Endpoints
- POST /api/register/ - Register user
- GET /api/users/ - List users
- GET /api/items/ - List items
- POST /api/items/ - Create item
- POST /api/token/ - Obtain JWT token
- POST /api/token/refresh/ - Refresh token

## Database
Currently using SQLite. To use MySQL, update settings.py DATABASES and ensure MySQL server is running.

## PC Frontend
- Admin: http://127.0.0.1:8000/admin/ (login: admin/admin123)
- Vendor: http://127.0.0.1:8000/vendor/ (after login as vendor)

## Mobile App
1. Install Expo CLI: npm install -g @expo/cli
2. Navigate to mobile/AkountoMobile/
3. Run: npx expo start
4. Scan QR code with Expo Go app on your phone
5. Update API_BASE_URL in src/services/api.js to your PC's IP, e.g., 'http://192.168.1.100:8000/api/'

## Features Implemented
- User authentication with roles (admin, vendor, client)
- Item management
- Sales and purchases with stock updates
- Basic API structure
- Web dashboards for PC
- Mobile app with navigation for clients

## Next Steps
- Implement full CRUD for sales, purchases, payments
- Add reports and analytics
- Enhance mobile UI
- Add push notifications
- Backup and security features