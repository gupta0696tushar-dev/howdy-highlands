"""
Compatibility patch for Django 1.11 to work with Python 3.14+
This patches django.utils.six.moves to work properly
"""
import sys
from urllib.parse import (
    quote, unquote, quote_plus, unquote_plus, urlencode,
    urljoin, urlparse, urlsplit, urlunsplit, parse_qs, parse_qsl
)
from urllib.request import url2pathname
from html import entities as html_entities_module
from html.parser import HTMLParser
import html.parser as html_parser_module

# Create compatibility module for django.utils.six.moves
class MovesModule:
    """Compatibility shim for django.utils.six.moves"""
    range = range
    html_entities = html_entities_module
    
    # Create html_parser module-like object
    class _HTMLParserModule:
        HTMLParser = HTMLParser
        # HTMLParseError was removed in Python 3.5+, create a compatibility class
        class HTMLParseError(Exception):
            pass
    
    html_parser = _HTMLParserModule()
    
    class urllib:
        class parse:
            quote = quote
            unquote = unquote
            quote_plus = quote_plus
            unquote_plus = unquote_plus
            urlencode = urlencode
            urljoin = urljoin
            urlparse = urlparse
            urlsplit = urlsplit
            urlunsplit = urlunsplit
            parse_qs = parse_qs
            parse_qsl = parse_qsl
        
        class request:
            url2pathname = url2pathname
        
        class error:
            pass

# Patch sys.modules before Django imports
moves_instance = MovesModule()
sys.modules['django.utils.six.moves'] = moves_instance
sys.modules['django.utils.six.moves.urllib'] = moves_instance.urllib
sys.modules['django.utils.six.moves.urllib.parse'] = moves_instance.urllib.parse
sys.modules['django.utils.six.moves.urllib.request'] = moves_instance.urllib.request
sys.modules['django.utils.six.moves.urllib.error'] = moves_instance.urllib.error
sys.modules['django.utils.six.moves.html_parser'] = moves_instance.html_parser
sys.modules['django.utils.six.moves.html_entities'] = moves_instance.html_entities

# Also patch the six module itself
try:
    import django.utils.six as six_module
    if not hasattr(six_module, 'moves'):
        six_module.moves = MovesModule()
except:
    pass

