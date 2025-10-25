import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from src.main import app
from src.models.user import User, db
from src.models.ticket import Ticket
from src.models.asset import Asset
from src.models.tool import Tool
from src.models.staff import Staff
from datetime import datetime, date

with app.app_context():
    # Create sample users
    admin = User(Username='admin', Email='admin@facilitiespro.com', Role='Admin')
    admin.set_password('admin123')

    manager = User(Username='sifiso.shezi', Email='sifiso@facilitiespro.com', Role='Manager')
    manager.set_password('manager123')

    tech1 = User(Username='john.doe', Email='john@facilitiespro.com', Role='Technician')
    tech1.set_password('tech123')
    
    db.session.add_all([admin, manager, tech1])
    db.session.commit()
    
    # Create sample tickets
    ticket1 = Ticket(
        Title='Air conditioning not working in Conference Room A',
        Description='The AC unit is not cooling properly',
        Priority='High',
        Status='Open',
        Category='HVAC',
        CreatedBy=manager.Username,
        Location='Conference Room A'
    )

    ticket2 = Ticket(
        Title='Broken light fixture in hallway',
        Description='Fluorescent light is flickering',
        Priority='Medium',
        Status='In Progress',
        Category='Electrical',
        CreatedBy=manager.Username,
        AssignedTo=tech1.Username,
        Location='Main Hallway'
    )
    
    db.session.add_all([ticket1, ticket2])
    
    # Create sample assets
    asset1 = Asset(
        SerialBarcode='AC-001',
        AssetType='HVAC',
        Description='Conference Room A Air Conditioner',
        RoomArea='Conference Room A',
        Condition='Fair',
        PurchaseDate=date(2020, 1, 15)
    )

    asset2 = Asset(
        SerialBarcode='PROJ-001',
        AssetType='Electronics',
        Description='Conference Room Projector',
        RoomArea='Conference Room A',
        Condition='Good',
        PurchaseDate=date(2022, 6, 10)
    )
    
    db.session.add_all([asset1, asset2])
    
    # Create sample tools
    tool1 = Tool(
        ToolName='Cordless Drill',
        ToolCategory='Power Tools',
        SerialNumber='CD-001',
        Condition='Good',
        Status='Available',
        Location='Tool Storage'
    )

    tool2 = Tool(
        ToolName='Multimeter',
        ToolCategory='Electrical',
        SerialNumber='MM-001',
        Condition='Good',
        Status='In Use',
        CheckedOutTo=tech1.Username,
        CheckedOutAt=datetime.utcnow(),
        Location='With Technician'
    )
    
    db.session.add_all([tool1, tool2])
    
    # Create sample staff
    staff1 = Staff(
        EmployeeID='EMP-001',
        FullName='Sifiso Shezi',
        Department='Facilities',
        Position='Facilities Manager',
        Email='sifiso@facilitiespro.com',
        Phone='+27-11-123-4567',
        Status='Active'
    )

    staff2 = Staff(
        EmployeeID='EMP-002',
        FullName='John Doe',
        Department='Maintenance',
        Position='Maintenance Technician',
        Email='john@facilitiespro.com',
        Phone='+27-11-123-4568',
        Status='Active'
    )
    
    db.session.add_all([staff1, staff2])
    
    db.session.commit()
    print('Sample data created successfully!')

