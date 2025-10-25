from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.service_provider import ServiceProvider, ProviderService, ProviderMetric, ProviderActivity, ServiceSchedule
from datetime import datetime, time

service_provider_bp = Blueprint('service_provider', __name__)

@service_provider_bp.route('/service-providers', methods=['GET'])
def get_service_providers():
    """Get all service providers"""
    try:
        providers = ServiceProvider.query.filter_by(status='active').all()
        
        return jsonify({
            'success': True,
            'data': [provider.to_dict() for provider in providers],
            'message': f'Retrieved {len(providers)} service providers'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve service providers',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-providers/<provider_code>', methods=['GET'])
def get_service_provider(provider_code):
    """Get specific service provider by code"""
    try:
        provider = ServiceProvider.query.filter_by(code=provider_code, status='active').first()
        
        if not provider:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service provider not found'
            }), 404
        
        return jsonify({
            'success': True,
            'data': provider.to_dict(),
            'message': 'Service provider retrieved successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve service provider',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-providers/<provider_code>/metrics', methods=['GET'])
def get_provider_metrics(provider_code):
    """Get metrics for a specific service provider"""
    try:
        provider = ServiceProvider.query.filter_by(code=provider_code, status='active').first()
        
        if not provider:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service provider not found'
            }), 404
        
        metrics = ProviderMetric.query.filter_by(provider_id=provider.id).order_by(ProviderMetric.display_order).all()
        
        return jsonify({
            'success': True,
            'data': [metric.to_dict() for metric in metrics],
            'message': f'Retrieved {len(metrics)} metrics for {provider.name}'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve provider metrics',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-providers/<provider_code>/activities', methods=['GET'])
def get_provider_activities(provider_code):
    """Get recent activities for a specific service provider"""
    try:
        provider = ServiceProvider.query.filter_by(code=provider_code, status='active').first()
        
        if not provider:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service provider not found'
            }), 404
        
        limit = request.args.get('limit', 10, type=int)
        activities = ProviderActivity.query.filter_by(provider_id=provider.id)\
                                         .order_by(ProviderActivity.activity_date.desc())\
                                         .limit(limit).all()
        
        return jsonify({
            'success': True,
            'data': [activity.to_dict() for activity in activities],
            'message': f'Retrieved {len(activities)} activities for {provider.name}'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve provider activities',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-schedules', methods=['POST'])
def create_service_schedule():
    """Create a new service schedule"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['provider_code', 'service_id', 'scheduled_date', 'scheduled_time']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'data': None,
                    'message': f'Missing required field: {field}'
                }), 400
        
        # Get provider
        provider = ServiceProvider.query.filter_by(code=data['provider_code'], status='active').first()
        if not provider:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service provider not found'
            }), 404
        
        # Get service
        service = ProviderService.query.filter_by(id=data['service_id'], provider_id=provider.id, is_active=True).first()
        if not service:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service not found'
            }), 404
        
        # Parse date and time
        try:
            scheduled_date = datetime.strptime(data['scheduled_date'], '%Y-%m-%d').date()
            scheduled_time = datetime.strptime(data['scheduled_time'], '%H:%M').time()
        except ValueError as e:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Invalid date or time format'
            }), 400
        
        # Create schedule
        schedule = ServiceSchedule(
            provider_id=provider.id,
            service_id=service.id,
            scheduled_date=scheduled_date,
            scheduled_time=scheduled_time,
            special_requirements=data.get('special_requirements'),
            requested_by=data.get('requested_by', 1)  # Default to user ID 1
        )
        
        db.session.add(schedule)
        
        # Create activity log
        activity = ProviderActivity(
            provider_id=provider.id,
            activity_type='service_scheduled',
            description=f'Service scheduled: {service.name} for {scheduled_date} at {scheduled_time}'
        )
        
        db.session.add(activity)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': schedule.to_dict(),
            'message': 'Service scheduled successfully'
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to create service schedule',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-schedules', methods=['GET'])
def get_service_schedules():
    """Get service schedules"""
    try:
        provider_code = request.args.get('provider_code')
        status = request.args.get('status')
        limit = request.args.get('limit', 50, type=int)
        
        query = ServiceSchedule.query
        
        if provider_code:
            provider = ServiceProvider.query.filter_by(code=provider_code).first()
            if provider:
                query = query.filter_by(provider_id=provider.id)
        
        if status:
            query = query.filter_by(status=status)
        
        schedules = query.order_by(ServiceSchedule.scheduled_date.desc()).limit(limit).all()
        
        return jsonify({
            'success': True,
            'data': [schedule.to_dict() for schedule in schedules],
            'message': f'Retrieved {len(schedules)} service schedules'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve service schedules',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/service-schedules/<int:schedule_id>', methods=['PUT'])
def update_service_schedule(schedule_id):
    """Update service schedule status"""
    try:
        data = request.get_json()
        
        schedule = ServiceSchedule.query.get(schedule_id)
        if not schedule:
            return jsonify({
                'success': False,
                'data': None,
                'message': 'Service schedule not found'
            }), 404
        
        # Update status if provided
        if 'status' in data:
            old_status = schedule.status
            schedule.status = data['status']
            
            # Create activity log for status change
            if old_status != data['status']:
                activity = ProviderActivity(
                    provider_id=schedule.provider_id,
                    activity_type='status_updated',
                    description=f'Service schedule status changed from {old_status} to {data["status"]}'
                )
                db.session.add(activity)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': schedule.to_dict(),
            'message': 'Service schedule updated successfully'
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to update service schedule',
            'errors': [str(e)]
        }), 500

@service_provider_bp.route('/dashboard/service-providers-summary', methods=['GET'])
def get_service_providers_summary():
    """Get summary data for all service providers for dashboard"""
    try:
        providers = ServiceProvider.query.filter_by(status='active').all()
        
        summary_data = {}
        
        for provider in providers:
            # Get latest metrics
            metrics = {}
            for metric in provider.metrics:
                metrics[metric.metric_name] = metric.metric_value
            
            # Get recent activities count
            recent_activities_count = ProviderActivity.query.filter_by(provider_id=provider.id)\
                                                          .filter(ProviderActivity.activity_date >= datetime.now().replace(hour=0, minute=0, second=0, microsecond=0))\
                                                          .count()
            
            summary_data[provider.code] = {
                'name': provider.name,
                'metrics': metrics,
                'recent_activities_today': recent_activities_count,
                'status': provider.status
            }
        
        return jsonify({
            'success': True,
            'data': summary_data,
            'message': 'Service providers summary retrieved successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'data': None,
            'message': 'Failed to retrieve service providers summary',
            'errors': [str(e)]
        }), 500

