from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class Tool(db.Model):
    __tablename__ = 'Tool'
    
    ToolID = db.Column(db.Integer, primary_key=True)
    ToolName = db.Column(db.String(200), nullable=False)
    ToolCategory = db.Column(db.String(50), nullable=True)
    SerialNumber = db.Column(db.String(100), unique=True, nullable=True)
    Condition = db.Column(db.String(20), nullable=False, default='Good')  # Good, Fair, Needs Repair, Broken
    Status = db.Column(db.String(20), nullable=False, default='Available')  # Available, In Use, Missing, Obsolete
    Location = db.Column(db.String(100), nullable=True)
    CheckedOutTo = db.Column(db.String(100), nullable=True)  # User name instead of FK
    CheckedOutAt = db.Column(db.DateTime, nullable=True)
    ExpectedReturnDate = db.Column(db.DateTime, nullable=True)
    Notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Tool {self.ToolName}>'

    def to_dict(self):
        return {
            'ToolID': self.ToolID,
            'ToolName': self.ToolName,
            'ToolCategory': self.ToolCategory,
            'SerialNumber': self.SerialNumber,
            'Condition': self.Condition,
            'Status': self.Status,
            'Location': self.Location,
            'CheckedOutTo': self.CheckedOutTo,
            'CheckedOutAt': self.CheckedOutAt.isoformat() if self.CheckedOutAt else None,
            'ExpectedReturnDate': self.ExpectedReturnDate.isoformat() if self.ExpectedReturnDate else None,
            'Notes': self.Notes
        }

