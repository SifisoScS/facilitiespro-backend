from flask import Blueprint, jsonify, request
from src.models.tool import Tool, db
from datetime import datetime

tool_bp = Blueprint('tool', __name__)

@tool_bp.route('/tools', methods=['GET'])
def get_tools():
    """Get all tools with optional filtering"""
    category = request.args.get('category')
    condition = request.args.get('condition')
    status = request.args.get('status')
    
    query = Tool.query
    
    if category:
        query = query.filter(Tool.ToolCategory == category)
    if condition:
        query = query.filter(Tool.Condition == condition)
    if status:
        query = query.filter(Tool.Status == status)
    
    tools = query.order_by(Tool.ToolID.desc()).all()
    return jsonify({
        'success': True,
        'data': [tool.to_dict() for tool in tools],
        'message': f'Retrieved {len(tools)} tools'
    })

@tool_bp.route('/tools', methods=['POST'])
def create_tool():
    """Create a new tool"""
    try:
        data = request.json
        
        tool = Tool(
            ToolName=data['ToolName'],
            ToolCategory=data.get('ToolCategory'),
            SerialNumber=data.get('SerialNumber'),
            Condition=data.get('Condition', 'Good'),
            Status=data.get('Status', 'Available'),
            Location=data.get('Location'),
            Notes=data.get('Notes')
        )
        
        db.session.add(tool)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': tool.to_dict(),
            'message': 'Tool created successfully'
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to create tool',
            'errors': [str(e)]
        }), 400

@tool_bp.route('/tools/<int:tool_id>', methods=['GET'])
def get_tool(tool_id):
    """Get a specific tool by ID"""
    tool = Tool.query.filter_by(ToolID=tool_id).first()
    if not tool:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Tool not found'
        }), 404
        
    return jsonify({
        'success': True,
        'data': tool.to_dict(),
        'message': 'Tool retrieved successfully'
    })

@tool_bp.route('/tools/<int:tool_id>', methods=['PUT'])
def update_tool(tool_id):
    """Update a tool"""
    try:
        tool = Tool.query.filter_by(ToolID=tool_id).first()
        if not tool:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool not found'
            }), 404
            
        data = request.json
        
        tool.ToolName = data.get('ToolName', tool.ToolName)
        tool.ToolCategory = data.get('ToolCategory', tool.ToolCategory)
        tool.SerialNumber = data.get('SerialNumber', tool.SerialNumber)
        tool.Condition = data.get('Condition', tool.Condition)
        tool.Status = data.get('Status', tool.Status)
        tool.Location = data.get('Location', tool.Location)
        tool.Notes = data.get('Notes', tool.Notes)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': tool.to_dict(),
            'message': 'Tool updated successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to update tool',
            'errors': [str(e)]
        }), 400

@tool_bp.route('/tools/<int:tool_id>', methods=['DELETE'])
def delete_tool(tool_id):
    """Delete a tool"""
    try:
        tool = Tool.query.filter_by(ToolID=tool_id).first()
        if not tool:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool not found'
            }), 404
            
        db.session.delete(tool)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': None,
            'message': 'Tool deleted successfully'
        }), 204
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to delete tool',
            'errors': [str(e)]
        }), 400

@tool_bp.route('/tools/<int:tool_id>/checkout', methods=['POST'])
def checkout_tool(tool_id):
    """Check out a tool to a user"""
    try:
        tool = Tool.query.filter_by(ToolID=tool_id).first()
        if not tool:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool not found'
            }), 404
            
        if tool.Status != 'Available':
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool is not available for checkout'
            }), 400
            
        data = request.json
        
        tool.CheckedOutTo = data['CheckedOutTo']
        tool.CheckedOutAt = datetime.utcnow()
        tool.ExpectedReturnDate = datetime.strptime(data['ExpectedReturnDate'], '%Y-%m-%d %H:%M:%S') if data.get('ExpectedReturnDate') else None
        tool.Status = 'In Use'
        tool.Notes = data.get('Notes', tool.Notes)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': tool.to_dict(),
            'message': 'Tool checked out successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to check out tool',
            'errors': [str(e)]
        }), 400

@tool_bp.route('/tools/<int:tool_id>/checkin', methods=['POST'])
def checkin_tool(tool_id):
    """Check in a tool"""
    try:
        tool = Tool.query.filter_by(ToolID=tool_id).first()
        if not tool:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool not found'
            }), 404
            
        if tool.Status != 'In Use':
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Tool is not checked out'
            }), 400
            
        data = request.json
        
        tool.CheckedOutTo = None
        tool.CheckedOutAt = None
        tool.ExpectedReturnDate = None
        tool.Status = 'Available'
        tool.Condition = data.get('Condition', tool.Condition)
        tool.Notes = data.get('Notes', tool.Notes)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': tool.to_dict(),
            'message': 'Tool checked in successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to check in tool',
            'errors': [str(e)]
        }), 400

@tool_bp.route('/tools/stats', methods=['GET'])
def get_tool_stats():
    """Get tool statistics"""
    try:
        total_tools = Tool.query.count()
        available_tools = Tool.query.filter_by(Status='Available').count()
        in_use_tools = Tool.query.filter_by(Status='In Use').count()
        tools_by_condition = db.session.query(Tool.Condition, db.func.count(Tool.ToolID)).group_by(Tool.Condition).all()
        tools_by_category = db.session.query(Tool.ToolCategory, db.func.count(Tool.ToolID)).group_by(Tool.ToolCategory).all()
        
        return jsonify({
            'success': True,
            'data': {
                'total_tools': total_tools,
                'available_tools': available_tools,
                'in_use_tools': in_use_tools,
                'by_condition': dict(tools_by_condition),
                'by_category': dict(tools_by_category)
            },
            'message': 'Tool statistics retrieved successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve tool statistics',
            'errors': [str(e)]
        }), 500

