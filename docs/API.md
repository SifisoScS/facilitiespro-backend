# FacilitiesPro API Documentation

## Overview

The FacilitiesPro API provides RESTful endpoints for managing facilities, assets, tools, work orders, staff, and service providers. All endpoints return JSON responses and follow standard HTTP status codes.

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently, the API uses session-based authentication. Future versions will include API key authentication.

## Response Format

All API responses follow this standard format:

```json
{
  "success": true|false,
  "data": <response_data>,
  "message": "Human readable message",
  "errors": ["error1", "error2"] // Only present on errors
}
```

## HTTP Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created successfully
- `204 No Content` - Resource deleted successfully
- `400 Bad Request` - Invalid request data
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Assets API

### List Assets
```http
GET /api/assets
```

**Query Parameters:**
- `asset_type` (optional) - Filter by asset type
- `condition` (optional) - Filter by condition (Good, Fair, Needs Repair, Broken)
- `building` (optional) - Filter by building
- `status` (optional) - Filter by status (Active, Inactive, Disposed)

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "AssetID": 1,
      "AssetType": "Computer",
      "Description": "Dell Laptop",
      "SerialBarcode": "DL001",
      "Building": "Main",
      "Floor": "2",
      "RoomArea": "Office 205",
      "AssignedTo": "IT Department",
      "PurchaseDate": "2023-01-15",
      "Condition": "Good",
      "WarrantyExpiry": "2026-01-15",
      "InspectionDue": "2025-01-15",
      "AssetStatus": "Active",
      "Notes": "Primary development laptop"
    }
  ],
  "message": "Retrieved 1 assets"
}
```

### Create Asset
```http
POST /api/assets
```

**Request Body:**
```json
{
  "AssetType": "Computer",
  "Description": "Dell Laptop",
  "SerialBarcode": "DL001",
  "Building": "Main",
  "Floor": "2",
  "RoomArea": "Office 205",
  "AssignedTo": "IT Department",
  "PurchaseDate": "2023-01-15",
  "Condition": "Good",
  "WarrantyExpiry": "2026-01-15",
  "InspectionDue": "2025-01-15",
  "AssetStatus": "Active",
  "Notes": "Primary development laptop"
}
```

### Get Asset by ID
```http
GET /api/assets/{id}
```

### Update Asset
```http
PUT /api/assets/{id}
```

### Delete Asset
```http
DELETE /api/assets/{id}
```

### Scan Asset by Barcode
```http
GET /api/assets/scan/{barcode}
```

### Asset Statistics
```http
GET /api/assets/stats
```

**Response:**
```json
{
  "success": true,
  "data": {
    "total_assets": 150,
    "active_assets": 142,
    "by_condition": {
      "Good": 120,
      "Fair": 20,
      "Needs Repair": 8,
      "Broken": 2
    },
    "by_type": {
      "Computer": 50,
      "Furniture": 40,
      "Equipment": 35,
      "Vehicle": 25
    }
  },
  "message": "Asset statistics retrieved successfully"
}
```

## Tools API

### List Tools
```http
GET /api/tools
```

**Query Parameters:**
- `category` (optional) - Filter by tool category
- `condition` (optional) - Filter by condition
- `status` (optional) - Filter by status (Available, In Use, Missing, Obsolete)

### Create Tool
```http
POST /api/tools
```

**Request Body:**
```json
{
  "ToolName": "Cordless Drill",
  "ToolCategory": "Power Tools",
  "SerialNumber": "CD001",
  "Condition": "Good",
  "Status": "Available",
  "Location": "Tool Room A",
  "Notes": "18V battery included"
}
```

### Check Out Tool
```http
POST /api/tools/{id}/checkout
```

**Request Body:**
```json
{
  "CheckedOutTo": "John Doe",
  "ExpectedReturnDate": "2025-09-01 17:00:00",
  "Notes": "For office renovation project"
}
```

### Check In Tool
```http
POST /api/tools/{id}/checkin
```

**Request Body:**
```json
{
  "Condition": "Good",
  "Notes": "Returned in good condition"
}
```

### Tool Statistics
```http
GET /api/tools/stats
```

## Tickets API

### List Tickets
```http
GET /api/tickets
```

**Query Parameters:**
- `status` (optional) - Filter by status (Open, In Progress, Resolved, Closed)
- `priority` (optional) - Filter by priority (Low, Medium, High)
- `category` (optional) - Filter by category
- `assigned_to` (optional) - Filter by assigned user

### Create Ticket
```http
POST /api/tickets
```

**Request Body:**
```json
{
  "Title": "Broken printer in office 205",
  "Description": "The printer is not responding to print commands",
  "Priority": "Medium",
  "Category": "Equipment",
  "Location": "Office 205, Building B",
  "AssignedTo": "John Doe",
  "CreatedBy": "Jane Smith"
}
```

### Update Ticket
```http
PUT /api/tickets/{id}
```

### Ticket Statistics
```http
GET /api/tickets/stats
```

## Staff API

### List Staff
```http
GET /api/staff
```

### Create Staff Member
```http
POST /api/staff
```

**Request Body:**
```json
{
  "EmployeeID": "EMP001",
  "FullName": "John Doe",
  "Department": "Facilities",
  "Position": "Technician",
  "Email": "john.doe@company.com",
  "Phone": "+27123456789",
  "Status": "Active",
  "HireDate": "2023-01-15"
}
```

## Service Providers API

### List Service Providers
```http
GET /api/service-providers
```

**Response:**
```json
{
  "success": true,
  "data": {
    "stores": {
      "name": "Stores & Infrastructure",
      "tagline": "Precision Management | ISO 41001 Excellence",
      "metrics": [
        {
          "metric_name": "Assets Under Management",
          "metric_value": "428"
        }
      ],
      "services": [
        {
          "name": "Asset Register Management"
        }
      ],
      "recent_activities": [
        {
          "description": "Asset PROJ-001 checked out"
        }
      ]
    }
  },
  "message": "Service providers retrieved successfully"
}
```

### Get Service Provider by Code
```http
GET /api/service-providers/{code}
```

### Schedule Service
```http
POST /api/service-schedules
```

**Request Body:**
```json
{
  "provider_code": "stores",
  "service_name": "Asset Register Management",
  "scheduled_date": "2025-09-01",
  "scheduled_time": "09:00:00",
  "special_requirements": "Barcode scanner required"
}
```

## Dashboard API

### Overall Statistics
```http
GET /api/dashboard/stats
```

**Response:**
```json
{
  "success": true,
  "data": {
    "overview": {
      "total_assets": 428,
      "active_assets": 420,
      "total_tools": 156,
      "available_tools": 142,
      "total_tickets": 23,
      "open_tickets": 12,
      "total_staff": 45,
      "active_staff": 43
    },
    "recent_activity": [
      {
        "type": "asset_checkout",
        "description": "Asset PROJ-001 checked out",
        "timestamp": "2025-08-27T10:30:00Z"
      }
    ]
  },
  "message": "Dashboard statistics retrieved successfully"
}
```

### Service Providers Summary
```http
GET /api/dashboard/service-providers-summary
```

## Error Handling

### Common Error Responses

**400 Bad Request:**
```json
{
  "success": false,
  "data": null,
  "message": "Invalid request data",
  "errors": ["Field 'name' is required"]
}
```

**404 Not Found:**
```json
{
  "success": false,
  "data": null,
  "message": "Resource not found",
  "errors": ["Asset with ID 999 not found"]
}
```

**500 Internal Server Error:**
```json
{
  "success": false,
  "data": null,
  "message": "Internal server error",
  "errors": ["Database connection failed"]
}
```

## Rate Limiting

Currently, no rate limiting is implemented. Future versions will include rate limiting for API protection.

## Versioning

The API is currently at version 1. Future versions will be accessible via `/api/v2/` etc.

## Examples

### Complete Asset Management Workflow

1. **Create an asset:**
```bash
curl -X POST http://localhost:5000/api/assets \
  -H "Content-Type: application/json" \
  -d '{
    "AssetType": "Computer",
    "Description": "Dell Laptop",
    "SerialBarcode": "DL001",
    "Building": "Main",
    "Floor": "2",
    "RoomArea": "Office 205"
  }'
```

2. **Scan the asset:**
```bash
curl http://localhost:5000/api/assets/scan/DL001
```

3. **Update asset condition:**
```bash
curl -X PUT http://localhost:5000/api/assets/1 \
  -H "Content-Type: application/json" \
  -d '{"Condition": "Fair"}'
```

### Tool Checkout Workflow

1. **Check out a tool:**
```bash
curl -X POST http://localhost:5000/api/tools/1/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "CheckedOutTo": "John Doe",
    "ExpectedReturnDate": "2025-09-01 17:00:00"
  }'
```

2. **Check in the tool:**
```bash
curl -X POST http://localhost:5000/api/tools/1/checkin \
  -H "Content-Type: application/json" \
  -d '{"Condition": "Good"}'
```

## Support

For API support and questions:
- Review this documentation
- Check the project README
- Submit issues through the project repository

