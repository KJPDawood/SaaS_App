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

## Deployment & Production

### Backend Deployment

1. **Environment Variables**:
   Create a `.env` file in backend/ with:
   ```
   DEBUG=False
   SECRET_KEY=your-secure-secret-key
   ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
   DB_NAME=akounto
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=localhost
   DB_PORT=3306
   ```

2. **Using Docker**:
   - Install Docker and Docker Compose.
   - Run: `docker-compose up --build`
   - This sets up MySQL and Django.

3. **Manual Setup**:
   - Install MySQL server.
   - Create database: `akounto`
   - Install dependencies: `pip install -r requirements.txt`
   - Run migrations: `python manage.py migrate`
   - Collect static: `python manage.py collectstatic`
   - Run server: `python manage.py runserver` (use Gunicorn for production)

4. **Production Server**:
   - Use Gunicorn: `gunicorn akounto.wsgi:application --bind 0.0.0.0:8000`
   - Use Nginx as reverse proxy.

### Mobile App Deployment

1. **Build for Production**:
   - `npx expo build:android` or `npx expo build:ios`
   - Or use EAS Build: `eas build --platform android`

2. **Publish to Stores**:
   - Submit APK/AAB to Google Play.
   - Submit IPA to App Store.

### Notes
- Update API_BASE_URL in mobile app to production server.
- Ensure CORS is configured for production domain.
- Use HTTPS in production.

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