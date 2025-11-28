"""
The flask application package.
"""

from flask import Flask
app = Flask(__name__)

import si_project.views
