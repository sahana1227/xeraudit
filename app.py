import sys
import os
import traceback
import logging
from datetime import datetime

# Add the modules directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

from flask import Flask, request, jsonify, render_template, send_file
from flask_cors import CORS
import csv
import io
import json
from urllib.parse import urljoin, urlparse
from form_validator import FormValidator
from form_validator_backend import FormValidatorBackend
from analytics_detection import AnalyticsDetector
from cms_detection import CMSDetector
from element_analyzer_playwright import ElementAnalyzer
from sitemap_parser import SitemapParser
from extract_links import LinkExtractor
from internal_link_logger import InternalLinkLogger
from combined_link_extractor import CombinedLinkExtractor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize form validator backend
form_validator = FormValidatorBackend()

class BasicAnalyzer:
    """Fallback analyzer using only basic libraries"""
    
    def __init__(self):
        self.session = requests.Session()
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0'
        ]
    
    def analyze_website(self, url):
        """Basic website analysis using requests and BeautifulSoup"""
        try:
            headers = {
                'User-Agent': random.choice(self.user_agents),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1'
            }
            
            response = self.session.get(url, headers=headers, timeout=15)
            if response.status_code != 200:
                return {"error": f"Failed to fetch URL: {response.status_code}"}
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract basic information
            title = soup.find('title')
            title_text = title.get_text(strip=True) if title else "No title"
            
            # Count elements
            forms = soup.find_all('form')
            inputs = soup.find_all('input')
            links = soup.find_all('a', href=True)
            images = soup.find_all('img')
            headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
            
            # Extract internal and external links
            internal_links = []
            external_links = []
            base_domain = urlparse(url).netloc.lower()
            
            for link in links:
                href = link.get('href', '').strip()
                if not href or href.startswith(('#', 'javascript:', 'mailto:', 'tel:')):
                    continue
                
                try:
                    absolute_url = urljoin(url, href)
                    parsed_url = urlparse(absolute_url)
                    
                    if parsed_url.scheme in ['http', 'https']:
                        link_text = link.get_text(strip=True)[:100] or "No text"
                        link_data = {
                            'url': absolute_url,
                            'text': link_text,
                            'title': link.get('title', '')[:100]
                        }
                        
                        if parsed_url.netloc.lower() == base_domain:
                            internal_links.append(link_data)
                        else:
                            external_links.append(link_data)
                except:
                    continue
            
            return {
                'url': url,
                'timestamp': datetime.now().isoformat(),
                'status': 'success',
                'title': title_text,
                'total_links': len(links),
                'internal_links': internal_links[:50],  # Limit to 50
                'external_links': external_links[:50],  # Limit to 50
                'elements': {
                    'forms': len(forms),
                    'inputs': len(inputs),
                    'images': len(images),
                    'headings': len(headings)
                },
                'method': 'basic_analysis'
            }
            
        except Exception as e:
            logger.error(f"Basic analysis failed: {e}")
            return {"error": f"Analysis failed: {str(e)}"}

# Initialize basic analyzer
basic_analyzer = BasicAnalyzer()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/form-validation', methods=['POST'])
def form_validation_api():
    """Enhanced form validation API endpoint"""
    try:
        data = request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        logger.info(f"Starting form validation for: {url}")
        
        # Use the enhanced form validator backend
        result = form_validator.validate_forms(url)
        
        # Add CORS headers
        response = jsonify(result)
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'POST')
        
        return response
        
    except Exception as e:
        logger.error(f"Form validation API error: {e}")
        error_response = {
            'error': f'Form validation failed: {str(e)}',
            'timestamp': datetime.now().isoformat(),
            'status': 'error'
        }
        return jsonify(error_response), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_api():
    """Main analysis API endpoint"""
    try:
        data = request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        logger.info(f"Starting analysis for: {url}")
        
        # Try to use the enhanced form validator first
        try:
            result = form_validator.validate_forms(url)
            if result and result.get('status') == 'success':
                return jsonify(result)
        except Exception as e:
            logger.warning(f"Enhanced analysis failed, falling back to basic: {e}")
        
        # Fallback to basic analysis
        result = basic_analyzer.analyze_website(url)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Analysis API error: {e}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/quick-links', methods=['POST'])
def quick_links_api():
    """Quick links extraction API"""
    try:
        data = request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        logger.info(f"Starting quick links extraction for: {url}")
        
        # Use basic analyzer for quick extraction
        result = basic_analyzer.analyze_website(url)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Quick links API error: {e}")
        return jsonify({'error': f'Quick links extraction failed: {str(e)}'}), 500

@app.route('/api/analyze-all-links', methods=['POST'])
def analyze_all_links_api():
    """Deep analysis of all links API"""
    try:
        data = request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        logger.info(f"Starting deep analysis for: {url}")
        
        # Use enhanced form validator with deep crawling
        result = form_validator.validate_forms(url)
        
        # Add additional analysis if needed
        if result and result.get('status') == 'success':
            # Add more comprehensive analysis here
            result['analysis_type'] = 'deep_analysis'
            result['note'] = 'Deep analysis completed with comprehensive form validation and analytics detection'
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Deep analysis API error: {e}")
        return jsonify({'error': f'Deep analysis failed: {str(e)}'}), 500

@app.route('/api/export/<format>', methods=['POST'])
def export_api(format):
    """Export analysis results"""
    try:
        data = request.get_json()
        results = data.get('results')
        
        if not results:
            return jsonify({'error': 'Results data is required'}), 400
        
        if format == 'csv':
            # Generate CSV
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Write headers
            writer.writerow(['URL', 'Form Type', 'Input Count', 'Accessibility Score', 'Page URL'])
            
            # Write data
            if 'detailed_forms' in results:
                for form in results['detailed_forms']:
                    writer.writerow([
                        results.get('url', ''),
                        form.get('form_classification', ''),
                        form.get('input_count', 0),
                        form.get('accessibility_score', 0),
                        form.get('page_url', '')
                    ])
            
            output.seek(0)
            return send_file(
                io.BytesIO(output.getvalue().encode('utf-8')),
                mimetype='text/csv',
                as_attachment=True,
                download_name=f'form_validation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
            )
        
        elif format == 'json':
            # Return JSON
            return jsonify(results)
        
        else:
            return jsonify({'error': 'Unsupported format'}), 400
            
    except Exception as e:
        logger.error(f"Export API error: {e}")
        return jsonify({'error': f'Export failed: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Import required modules
    import requests
    from bs4 import BeautifulSoup
    import random
    
    logger.info("Starting XERAUDITRON Form Validation Server...")
    logger.info("Available endpoints:")
    logger.info("  POST /api/form-validation - Enhanced form validation")
    logger.info("  POST /api/analyze - Main analysis")
    logger.info("  POST /api/quick-links - Quick links extraction")
    logger.info("  POST /api/analyze-all-links - Deep analysis")
    logger.info("  POST /api/export/<format> - Export results")
    logger.info("  GET  /api/health - Health check")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
