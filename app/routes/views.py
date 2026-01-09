"""
View Routes - Serves HTML Pages
"""
from flask import Blueprint, render_template

views_bp = Blueprint('views', __name__)


@views_bp.route('/')
def index():
    """Home page."""
    return render_template('index.html')


@views_bp.route('/results')
def results():
    """Results page."""
    return render_template('results.html')


@views_bp.route('/about')
def about():
    """About page."""
    return render_template('about.html')