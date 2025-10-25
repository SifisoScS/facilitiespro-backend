from flask import Blueprint, jsonify, request
from src.models.asset import Asset, db
from datetime import datetime

asset_bp = Blueprint('asset', __name__)

@asset_bp.route('/assets', methods=['GET'])
def get_assets():
    """Get all assets with optional filtering"""
    asset_type = request.args.get('asset_type')
    condition = request.args.get('condition')
    building = request.args.get('building')
    status = request.args.get('status')
    
    query = Asset.query
    
    if asset_type:
        query = query.filter(Asset.AssetType == asset_type)
    if condition:
        query = query.filter(Asset.Condition == condition)
    if building:
        query = query.filter(Asset.Building == building)
    if status:
        query = query.filter(Asset.AssetStatus == status)
    
    assets = query.order_by(Asset.AssetID.desc()).all()
    return jsonify({
        'success': True,
        'data': [asset.to_dict() for asset in assets],
        'message': f'Retrieved {len(assets)} assets'
    })

@asset_bp.route('/assets', methods=['POST'])
def create_asset():
    """Create a new asset"""
    try:
        data = request.json
        
        asset = Asset(
            AssetType=data.get('AssetType'),
            Description=data.get('Description'),
            SerialBarcode=data.get('SerialBarcode'),
            Building=data.get('Building'),
            Floor=data.get('Floor'),
            RoomArea=data.get('RoomArea'),
            AssignedTo=data.get('AssignedTo'),
            Condition=data.get('Condition', 'Good'),
            AssetStatus=data.get('AssetStatus', 'Active'),
            Notes=data.get('Notes'),
            PurchaseDate=datetime.strptime(data['PurchaseDate'], '%Y-%m-%d').date() if data.get('PurchaseDate') else None,
            WarrantyExpiry=datetime.strptime(data['WarrantyExpiry'], '%Y-%m-%d').date() if data.get('WarrantyExpiry') else None,
            InspectionDue=datetime.strptime(data['InspectionDue'], '%Y-%m-%d').date() if data.get('InspectionDue') else None
        )
        
        db.session.add(asset)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': asset.to_dict(),
            'message': 'Asset created successfully'
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to create asset',
            'errors': [str(e)]
        }), 400

@asset_bp.route('/assets/<int:asset_id>', methods=['GET'])
def get_asset(asset_id):
    """Get a specific asset by ID"""
    asset = Asset.query.filter_by(AssetID=asset_id).first()
    if not asset:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Asset not found'
        }), 404
        
    return jsonify({
        'success': True,
        'data': asset.to_dict(),
        'message': 'Asset retrieved successfully'
    })

@asset_bp.route('/assets/<int:asset_id>', methods=['PUT'])
def update_asset(asset_id):
    """Update an asset"""
    try:
        asset = Asset.query.filter_by(AssetID=asset_id).first()
        if not asset:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Asset not found'
            }), 404
            
        data = request.json
        
        asset.AssetType = data.get('AssetType', asset.AssetType)
        asset.Description = data.get('Description', asset.Description)
        asset.SerialBarcode = data.get('SerialBarcode', asset.SerialBarcode)
        asset.Building = data.get('Building', asset.Building)
        asset.Floor = data.get('Floor', asset.Floor)
        asset.RoomArea = data.get('RoomArea', asset.RoomArea)
        asset.AssignedTo = data.get('AssignedTo', asset.AssignedTo)
        asset.Condition = data.get('Condition', asset.Condition)
        asset.AssetStatus = data.get('AssetStatus', asset.AssetStatus)
        asset.Notes = data.get('Notes', asset.Notes)
        
        if data.get('PurchaseDate'):
            asset.PurchaseDate = datetime.strptime(data['PurchaseDate'], '%Y-%m-%d').date()
        if data.get('WarrantyExpiry'):
            asset.WarrantyExpiry = datetime.strptime(data['WarrantyExpiry'], '%Y-%m-%d').date()
        if data.get('InspectionDue'):
            asset.InspectionDue = datetime.strptime(data['InspectionDue'], '%Y-%m-%d').date()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': asset.to_dict(),
            'message': 'Asset updated successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to update asset',
            'errors': [str(e)]
        }), 400

@asset_bp.route('/assets/<int:asset_id>', methods=['DELETE'])
def delete_asset(asset_id):
    """Delete an asset"""
    try:
        asset = Asset.query.filter_by(AssetID=asset_id).first()
        if not asset:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Asset not found'
            }), 404
            
        db.session.delete(asset)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': None,
            'message': 'Asset deleted successfully'
        }), 204
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to delete asset',
            'errors': [str(e)]
        }), 400

@asset_bp.route('/assets/scan/<string:barcode>', methods=['GET'])
def scan_asset(barcode):
    """Get asset by barcode/serial number"""
    asset = Asset.query.filter_by(SerialBarcode=barcode).first()
    
    if not asset:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Asset not found',
            'errors': ['No asset found with this barcode']
        }), 404
    
    return jsonify({
        'success': True,
        'data': asset.to_dict(),
        'message': 'Asset found successfully'
    })

@asset_bp.route('/assets/stats', methods=['GET'])
def get_asset_stats():
    """Get asset statistics"""
    try:
        total_assets = Asset.query.count()
        active_assets = Asset.query.filter_by(AssetStatus='Active').count()
        assets_by_condition = db.session.query(Asset.Condition, db.func.count(Asset.AssetID)).group_by(Asset.Condition).all()
        assets_by_type = db.session.query(Asset.AssetType, db.func.count(Asset.AssetID)).group_by(Asset.AssetType).all()
        
        return jsonify({
            'success': True,
            'data': {
                'total_assets': total_assets,
                'active_assets': active_assets,
                'by_condition': dict(assets_by_condition),
                'by_type': dict(assets_by_type)
            },
            'message': 'Asset statistics retrieved successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve asset statistics',
            'errors': [str(e)]
        }), 500

