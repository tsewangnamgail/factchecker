"""
API Routes - Handles AJAX/Fetch Requests
"""
from flask import Blueprint, request, jsonify, current_app
import uuid

from app.services.pipeline import FactCheckPipeline
from app.utils import is_valid_url

api_bp = Blueprint('api', __name__)


@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "message": "Fact-Checker API is running"
    })


@api_bp.route('/validate-url', methods=['POST'])
def validate_url():
    """Validate a single URL."""
    data = request.get_json()
    url = data.get('url', '')
    
    is_valid = is_valid_url(url)
    
    return jsonify({
        "url": url,
        "valid": is_valid
    })


@api_bp.route('/fact-check', methods=['POST'])
def fact_check():
    """Main fact-checking endpoint."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        urls = data.get('urls', [])
        
        # Validate URLs
        if not urls:
            return jsonify({"error": "No URLs provided"}), 400
        
        max_urls = current_app.config.get('MAX_URLS', 10)
        if len(urls) > max_urls:
            return jsonify({"error": f"Maximum {max_urls} URLs allowed"}), 400
        
        # Validate each URL
        valid_urls = []
        invalid_urls = []
        
        for url in urls:
            url = url.strip()
            if is_valid_url(url):
                valid_urls.append(url)
            else:
                invalid_urls.append(url)
        
        if not valid_urls:
            return jsonify({
                "error": "No valid URLs provided",
                "invalid_urls": invalid_urls
            }), 400
        
        # Generate session ID
        session_id = str(uuid.uuid4())[:8]
        
        # Process URLs
        current_app.logger.info(f"Processing {len(valid_urls)} URLs (session: {session_id})")
        
        pipeline = FactCheckPipeline(session_id=session_id)
        result, source_infos = pipeline.process_urls(valid_urls)
        
        # Prepare response
        response = {
            "success": True,
            "session_id": session_id,
            "result": result.to_dict(),
            "sources": [info.to_dict() for info in source_infos],
            "invalid_urls": invalid_urls if invalid_urls else None
        }
        
        return jsonify(response)
    
    except ValueError as e:
        current_app.logger.error(f"Validation error: {e}")
        return jsonify({"error": str(e)}), 400
    
    except Exception as e:
        current_app.logger.error(f"Fact-check error: {e}")
        return jsonify({"error": "An error occurred during analysis"}), 500


@api_bp.route('/sources', methods=['GET'])
def get_source_weights():
    """Get source credibility weights."""
    weights = current_app.config.get('SOURCE_WEIGHTS', {})
    return jsonify({"source_weights": weights})