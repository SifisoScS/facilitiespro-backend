# FacilitiesPro Project Structure

## Overview
This is a comprehensive facilities management system built with Flask backend and modern web frontend, designed for SQL Server database integration.

## Project Structure

```
facilitiespro-backend/
├── README.md                          # Project documentation
├── PROJECT_STRUCTURE.md               # This file - project structure guide
├── requirements.txt                   # Python dependencies
├── .gitignore                        # Git ignore file
├── .env.example                      # Environment variables template
├── run.py                           # Application entry point
├── config.py                        # Configuration settings
│
├── src/                             # Source code directory
│   ├── __init__.py                  # Package initialization
│   ├── main.py                      # Flask application factory
│   │
│   ├── models/                      # Database models (SQLAlchemy)
│   │   ├── __init__.py
│   │   ├── user.py                  # User model with authentication
│   │   ├── staff.py                 # Staff management model
│   │   ├── asset.py                 # Asset tracking model
│   │   ├── tool.py                  # Tool management model
│   │   ├── ticket.py                # Work order/ticket model
│   │   └── service_provider.py      # Service provider model
│   │
│   ├── routes/                      # API route handlers
│   │   ├── __init__.py
│   │   ├── user.py                  # User authentication routes
│   │   ├── staff.py                 # Staff management routes
│   │   ├── asset.py                 # Asset management routes
│   │   ├── tool.py                  # Tool management routes
│   │   ├── ticket.py                # Ticket/work order routes
│   │   ├── service_provider.py      # Service provider routes
│   │   └── dashboard.py             # Dashboard statistics routes
│   │
│   ├── static/                      # Static web files
│   │   ├── index.html               # Main application interface
│   │   ├── app.js                   # Frontend JavaScript logic
│   │   └── assets/                  # Static assets (images, icons)
│   │
│   └── utils/                       # Utility functions
│       ├── __init__.py
│       ├── auth.py                  # Authentication utilities
│       └── helpers.py               # General helper functions
│
├── sql/                             # Database scripts
│   ├── facilities_stores_schema.sql # Complete database schema
│   ├── sample_data.sql              # Sample data for testing
│   └── migrations/                  # Database migration scripts
│       └── README.md
│
├── scripts/                         # Utility scripts
│   ├── create_sample_data.py        # Generate sample data
│   ├── create_service_provider_data.py # Service provider data
│   └── database_setup.py            # Database initialization
│
├── tests/                           # Test files
│   ├── __init__.py
│   ├── test_models.py               # Model tests
│   ├── test_routes.py               # Route tests
│   └── test_utils.py                # Utility tests
│
├── docs/                            # Documentation
│   ├── API.md                       # API documentation
│   ├── DEPLOYMENT.md                # Deployment guide
│   ├── DATABASE.md                  # Database setup guide
│   └── USER_GUIDE.md                # User manual
│
└── deployment/                      # Deployment configurations
    ├── docker/                      # Docker configurations
    │   ├── Dockerfile
    │   └── docker-compose.yml
    ├── nginx/                       # Nginx configurations
    │   └── facilitiespro.conf
    └── systemd/                     # Systemd service files
        └── facilitiespro.service
```

## Key Components

### Backend (Flask)
- **Models**: SQLAlchemy models aligned with SQL Server schema
- **Routes**: RESTful API endpoints for all functionality
- **Authentication**: User management and role-based access
- **Database**: SQL Server integration with proper schema

### Frontend (HTML/CSS/JavaScript)
- **Modern UI**: Professional command center interface
- **Responsive Design**: Mobile-optimized layouts
- **Interactive Features**: Real-time updates and dynamic content
- **Service Provider Management**: Comprehensive provider dashboard

### Database (SQL Server)
- **Normalized Schema**: Proper relational design
- **CamelCase Naming**: SQL Server standard naming convention
- **Constraints**: Data integrity and validation
- **Indexes**: Optimized for performance

## Features

### Core Functionality
- **Asset Management**: Complete asset tracking and lifecycle management
- **Tool Management**: Tool checkout/checkin system with user tracking
- **Work Orders**: Ticket system for maintenance and requests
- **Staff Management**: Employee information and role management
- **Service Providers**: External service provider management

### Advanced Features
- **Dashboard Analytics**: Real-time metrics and KPIs
- **Barcode Scanning**: Asset and tool identification
- **Mobile Support**: Full mobile device compatibility
- **API Integration**: RESTful APIs for all operations
- **Role-based Access**: Security and permission management

## Technology Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: SQL Server with SQLAlchemy ORM
- **Authentication**: Werkzeug password hashing
- **API**: RESTful JSON APIs
- **CORS**: Cross-origin resource sharing enabled

### Frontend
- **HTML5**: Modern semantic markup
- **CSS3**: Responsive design with Flexbox/Grid
- **JavaScript**: ES6+ with async/await
- **UI Framework**: Custom professional interface
- **Icons**: Professional icon set

### Database
- **SQL Server**: Enterprise database system
- **ODBC**: Database connectivity
- **Migrations**: Version-controlled schema changes
- **Backup**: Automated backup strategies

## Development Workflow

### Setup
1. Install Python dependencies: `pip install -r requirements.txt`
2. Configure database connection in `.env`
3. Run database schema: Execute `sql/facilities_stores_schema.sql`
4. Create sample data: `python scripts/create_sample_data.py`
5. Start application: `python src/main.py`

### Testing
1. Run unit tests: `python -m pytest tests/`
2. Test API endpoints with Postman or curl
3. Verify frontend functionality in browser
4. Check mobile responsiveness

### Deployment
1. Configure production environment variables
2. Set up SQL Server database
3. Deploy using provided deployment configurations
4. Configure reverse proxy (Nginx)
5. Set up monitoring and logging

## Security Considerations

### Authentication
- Password hashing with Werkzeug
- Session management
- Role-based access control
- API key authentication (future)

### Database
- SQL injection prevention with SQLAlchemy
- Input validation and sanitization
- Database connection security
- Regular security updates

### Application
- HTTPS enforcement in production
- CORS configuration
- Input validation
- Error handling without information disclosure

## Maintenance

### Regular Tasks
- Database backups
- Log rotation
- Security updates
- Performance monitoring

### Monitoring
- Application logs
- Database performance
- User activity
- System resources

## Support

### Documentation
- API documentation in `docs/API.md`
- Deployment guide in `docs/DEPLOYMENT.md`
- User manual in `docs/USER_GUIDE.md`
- Database setup in `docs/DATABASE.md`

### Contact
- Technical support through project repository
- User training materials available
- Regular updates and feature releases

