"""
The flask application package.
"""

from flask import Flask
app = Flask(__name__)

import Smart_To_Do_List.views
