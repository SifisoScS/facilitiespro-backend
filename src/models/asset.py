from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class Asset(db.Model):
    __tablename__ = 'Asset'
    
    AssetID = db.Column(db.Integer, primary_key=True)
    AssetType = db.Column(db.String(50), nullable=True)
    Description = db.Column(db.Text, nullable=True)
    SerialBarcode = db.Column(db.String(100), unique=True, nullable=True)
    Building = db.Column(db.String(50), nullable=True)
    Floor = db.Column(db.String(20), nullable=True)
    RoomArea = db.Column(db.String(100), nullable=True)
    AssignedTo = db.Column(db.String(100), nullable=True)  # Department name instead of FK
    PurchaseDate = db.Column(db.Date, nullable=True)
    Condition = db.Column(db.String(20), nullable=False, default='Good')  # Good, Fair, Needs Repair, Broken
    WarrantyExpiry = db.Column(db.Date, nullable=True)
    InspectionDue = db.Column(db.Date, nullable=True)
    AssetStatus = db.Column(db.String(20), nullable=False, default='Active')  # Active, Inactive, Disposed
    Notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Asset {self.AssetID}: {self.Description}>'

    def to_dict(self):
        return {
            'AssetID': self.AssetID,
            'AssetType': self.AssetType,
            'Description': self.Description,
            'SerialBarcode': self.SerialBarcode,
            'Building': self.Building,
            'Floor': self.Floor,
            'RoomArea': self.RoomArea,
            'AssignedTo': self.AssignedTo,
            'PurchaseDate': self.PurchaseDate.isoformat() if self.PurchaseDate else None,
            'Condition': self.Condition,
            'WarrantyExpiry': self.WarrantyExpiry.isoformat() if self.WarrantyExpiry else None,
            'InspectionDue': self.InspectionDue.isoformat() if self.InspectionDue else None,
            'AssetStatus': self.AssetStatus,
            'Notes': self.Notes
        }

