# FacilitiesPro - Comprehensive Facilities Management System

## Overview

FacilitiesPro is a modern, comprehensive facilities management system designed for Derivco Durban. It provides a professional command center interface for managing assets, tools, work orders, staff, and service providers with real-time analytics and mobile optimization.

## Features

### 🏢 **Core Management**
- **Asset Management**: Complete asset lifecycle tracking with barcode scanning
- **Tool Management**: Tool checkout/checkin system with user accountability
- **Work Order System**: Ticket management with priority and status tracking
- **Staff Management**: Employee information and role-based access control
- **Service Provider Management**: External service provider coordination

### 📊 **Analytics & Reporting**
- **Real-time Dashboard**: Live metrics and KPIs
- **Performance Analytics**: Service provider performance tracking
- **Compliance Monitoring**: ISO 41001 compliance tracking
- **Activity Logging**: Comprehensive audit trails

### 📱 **Modern Interface**
- **Professional UI**: Executive-level command center design
- **Mobile Optimized**: Full mobile device compatibility
- **Responsive Design**: Seamless experience across all devices
- **Touch-friendly**: Optimized for tablet and mobile interactions

## Technology Stack

- **Backend**: Flask (Python) with SQLAlchemy ORM
- **Database**: SQL Server with optimized schema
- **Frontend**: Modern HTML5/CSS3/JavaScript
- **Authentication**: Secure password hashing and session management
- **API**: RESTful JSON APIs with comprehensive error handling

## Quick Start

### Prerequisites
- Python 3.8+
- SQL Server 2019+
- ODBC Driver 17 for SQL Server

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd facilitiespro-backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database**
   - Copy `.env.example` to `.env`
   - Update database connection string
   - Execute `sql/facilities_stores_schema.sql` in SQL Server

5. **Initialize sample data**
   ```bash
   python scripts/create_sample_data.py
   python scripts/create_service_provider_data.py
   ```

6. **Run the application**
   ```bash
   python src/main.py
   ```

7. **Access the application**
   - Open browser to `http://localhost:5000`
   - Use the professional command center interface

## Project Structure

```
facilitiespro-backend/
├── src/                    # Source code
│   ├── models/            # Database models
│   ├── routes/            # API endpoints
│   ├── static/            # Frontend files
│   └── utils/             # Utility functions
├── sql/                   # Database scripts
├── scripts/               # Utility scripts
├── docs/                  # Documentation
├── tests/                 # Test files
└── deployment/            # Deployment configs
```

## API Endpoints

### Assets
- `GET /api/assets` - List all assets
- `POST /api/assets` - Create new asset
- `GET /api/assets/{id}` - Get specific asset
- `PUT /api/assets/{id}` - Update asset
- `DELETE /api/assets/{id}` - Delete asset
- `GET /api/assets/scan/{barcode}` - Scan asset by barcode

### Tools
- `GET /api/tools` - List all tools
- `POST /api/tools` - Create new tool
- `POST /api/tools/{id}/checkout` - Check out tool
- `POST /api/tools/{id}/checkin` - Check in tool
- `GET /api/tools/stats` - Tool statistics

### Tickets
- `GET /api/tickets` - List all tickets
- `POST /api/tickets` - Create new ticket
- `PUT /api/tickets/{id}` - Update ticket status
- `GET /api/tickets/stats` - Ticket statistics

### Service Providers
- `GET /api/service-providers` - List all providers
- `GET /api/service-providers/{code}` - Get specific provider
- `POST /api/service-schedules` - Schedule service

### Dashboard
- `GET /api/dashboard/stats` - Overall statistics
- `GET /api/dashboard/service-providers-summary` - Provider summary

## Database Schema

The application uses a normalized SQL Server database with the following main tables:

- **User**: User authentication and roles
- **Staff**: Employee information
- **Asset**: Asset tracking and management
- **Tool**: Tool inventory and checkout
- **Ticket**: Work order and maintenance requests
- **ServiceProviders**: External service provider management

See `sql/facilities_stores_schema.sql` for complete schema definition.

## Configuration

### Environment Variables
Create a `.env` file with the following variables:

```env
# Database Configuration
DATABASE_URL=mssql+pyodbc://username:password@server/database?driver=ODBC+Driver+17+for+SQL+Server

# Application Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DEBUG=True

# CORS Configuration
CORS_ORIGINS=*
```

### Database Connection
The application connects to SQL Server using SQLAlchemy with the pyodbc driver. Ensure the ODBC Driver 17 for SQL Server is installed and configured.

## Deployment

### Production Deployment
1. Set environment variables for production
2. Configure SQL Server database
3. Use a production WSGI server (Gunicorn recommended)
4. Set up reverse proxy (Nginx)
5. Configure SSL/TLS certificates

### Docker Deployment
```bash
docker build -t facilitiespro .
docker run -p 5000:5000 facilitiespro
```

See `deployment/` directory for detailed deployment configurations.

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

Test API endpoints:
```bash
# Test asset creation
curl -X POST http://localhost:5000/api/assets \
  -H "Content-Type: application/json" \
  -d '{"AssetType":"Computer","Description":"Dell Laptop"}'

# Test tool checkout
curl -X POST http://localhost:5000/api/tools/1/checkout \
  -H "Content-Type: application/json" \
  -d '{"CheckedOutTo":"John Doe","ExpectedReturnDate":"2025-09-01 17:00:00"}'
```

## Security

### Authentication
- Secure password hashing using Werkzeug
- Session-based authentication
- Role-based access control

### Database Security
- SQL injection prevention with SQLAlchemy
- Input validation and sanitization
- Secure connection strings

### Application Security
- CORS configuration
- Input validation
- Error handling without information disclosure

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## Support

### Documentation
- **API Documentation**: `docs/API.md`
- **Deployment Guide**: `docs/DEPLOYMENT.md`
- **Database Setup**: `docs/DATABASE.md`
- **User Guide**: `docs/USER_GUIDE.md`

### Getting Help
- Check the documentation in the `docs/` directory
- Review the project structure in `PROJECT_STRUCTURE.md`
- Submit issues through the project repository

## License

This project is proprietary software developed for Derivco Durban facilities management.

## Changelog

### Version 2.0.0 (Current)
- Complete SQL Server schema alignment
- Service provider management system
- Professional command center interface
- Mobile optimization
- Real-time analytics dashboard
- Comprehensive API endpoints

### Version 1.0.0
- Initial release with basic functionality
- Asset and tool management
- Work order system
- Staff management

---

**Developed for Derivco Durban Facilities Management**  
*Building the framework for operational excellence through disciplined asset management*

