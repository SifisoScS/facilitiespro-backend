from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class Staff(db.Model):
    __tablename__ = 'Staff'
    
    StaffID = db.Column(db.Integer, primary_key=True)
    EmployeeID = db.Column(db.String(50), unique=True, nullable=False)
    FullName = db.Column(db.String(200), nullable=False)
    Department = db.Column(db.String(100), nullable=True)
    Position = db.Column(db.String(100), nullable=True)
    Email = db.Column(db.String(120), nullable=True)
    Phone = db.Column(db.String(20), nullable=True)
    Status = db.Column(db.String(20), nullable=False, default='Active')  # Active, Inactive
    HireDate = db.Column(db.Date, nullable=True)
    Notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Staff {self.EmployeeID}: {self.FullName}>'

    def to_dict(self):
        return {
            'StaffID': self.StaffID,
            'EmployeeID': self.EmployeeID,
            'FullName': self.FullName,
            'Department': self.Department,
            'Position': self.Position,
            'Email': self.Email,
            'Phone': self.Phone,
            'Status': self.Status,
            'HireDate': self.HireDate.isoformat() if self.HireDate else None,
            'Notes': self.Notes
        }

