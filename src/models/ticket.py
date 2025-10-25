from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class Ticket(db.Model):
    __tablename__ = 'Ticket'
    
    TicketID = db.Column(db.Integer, primary_key=True)
    Title = db.Column(db.String(200), nullable=False)
    Description = db.Column(db.Text, nullable=True)
    Priority = db.Column(db.String(20), nullable=False, default='Medium')  # Low, Medium, High
    Status = db.Column(db.String(20), nullable=False, default='Open')  # Open, In Progress, Resolved, Closed
    Category = db.Column(db.String(50), nullable=True)
    AssignedTo = db.Column(db.String(100), nullable=True)  # User name instead of FK
    CreatedBy = db.Column(db.String(100), nullable=False)  # User name instead of FK
    Location = db.Column(db.String(100), nullable=True)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow)
    UpdatedAt = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ResolvedAt = db.Column(db.DateTime, nullable=True)
    Notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Ticket {self.Title}>'

    def to_dict(self):
        return {
            'TicketID': self.TicketID,
            'Title': self.Title,
            'Description': self.Description,
            'Priority': self.Priority,
            'Status': self.Status,
            'Category': self.Category,
            'AssignedTo': self.AssignedTo,
            'CreatedBy': self.CreatedBy,
            'Location': self.Location,
            'CreatedAt': self.CreatedAt.isoformat() if self.CreatedAt else None,
            'UpdatedAt': self.UpdatedAt.isoformat() if self.UpdatedAt else None,
            'ResolvedAt': self.ResolvedAt.isoformat() if self.ResolvedAt else None,
            'Notes': self.Notes
        }

