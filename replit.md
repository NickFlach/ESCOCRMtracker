# ESCO AI CRM

## Overview

This is a Customer Relationship Management (CRM) system built with Flask, designed to help manage contacts, deals, and interactions. The application follows a traditional MVC pattern with server-side rendered templates and provides a complete CRUD interface for managing customer relationships.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Database ORM**: SQLAlchemy with Flask-SQLAlchemy extension
- **Form Handling**: Flask-WTF with WTForms for form validation
- **Template Engine**: Jinja2 (Flask's default templating engine)
- **Session Management**: Flask's built-in session handling with configurable secret key

### Frontend Architecture
- **UI Framework**: Bootstrap 5 with dark theme
- **Icons**: Font Awesome 6.0
- **JavaScript**: Vanilla JavaScript with Bootstrap components
- **Styling**: Custom CSS overrides for ESCO branding

### Database Design
The system uses a relational database structure with three main entities:
- **Contact**: Core customer information (name, email, company, phone)
- **Deal**: Sales opportunities linked to contacts with status tracking
- **Interaction**: Communication logs that can be linked to both contacts and deals

## Key Components

### Models (models.py)
- **Contact Model**: Primary entity for customer information with cascade delete relationships
- **Deal Model**: Sales opportunity tracking with status management (Prospect, Proposal Sent, Won, Lost)
- **Interaction Model**: Communication logging system with flexible linking to contacts and deals

### Forms (forms.py)
- **ContactForm**: Basic contact information validation
- **DealForm**: Deal creation with dynamic contact selection and status management
- **InteractionForm**: Interaction logging with optional contact/deal linking

### Routes (routes.py)
- Dashboard with summary statistics and recent activity
- Full CRUD operations for contacts, deals, and interactions
- Search and filtering capabilities across all entities
- RESTful URL patterns for resource management

### Templates
- **Base Template**: Consistent navigation and Bootstrap integration
- **Dashboard**: Statistics overview and recent activity display
- **Entity Templates**: Dedicated views for contacts, deals, and interactions
- **Form Templates**: Reusable form layouts with validation display

## Data Flow

1. **User Request**: Browser sends request to Flask application
2. **Route Handling**: Flask routes process the request and handle business logic
3. **Database Operations**: SQLAlchemy ORM handles database interactions
4. **Template Rendering**: Jinja2 renders HTML templates with data
5. **Response**: Complete HTML page sent back to browser

### Form Submission Flow
1. User submits form data
2. Flask-WTF validates form data
3. Valid data creates/updates database records via SQLAlchemy
4. User redirected to appropriate view with success/error messages

## External Dependencies

### Python Packages
- **Flask**: Core web framework
- **Flask-SQLAlchemy**: Database ORM integration
- **Flask-WTF**: Form handling and CSRF protection
- **WTForms**: Form validation library
- **Werkzeug**: WSGI utilities and middleware

### Frontend Dependencies (CDN)
- **Bootstrap 5**: UI framework with dark theme variant
- **Font Awesome 6**: Icon library
- **Bootstrap JavaScript**: Interactive components

### Database
- **PostgreSQL**: Primary database (configurable via DATABASE_URL environment variable)
- **SQLite**: Development fallback option

## Deployment Strategy

### Environment Configuration
- **DATABASE_URL**: PostgreSQL connection string for production
- **SESSION_SECRET**: Secure session key for production
- **Development Mode**: Debug enabled with local database fallback

### Production Considerations
- **Proxy Configuration**: ProxyFix middleware for reverse proxy deployments
- **Connection Pooling**: SQLAlchemy engine configured with connection recycling
- **Static Files**: Served via Flask in development, should use CDN/reverse proxy in production

### Application Structure
- **app.py**: Application factory and configuration
- **main.py**: Entry point for deployment
- **Database Initialization**: Automatic table creation on startup
- **Error Handling**: Basic logging configuration for debugging

The application is designed for easy deployment on platforms like Heroku, Railway, or similar PaaS providers with minimal configuration changes.