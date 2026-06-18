"""墨格 InkGrid — 排版引擎"""
from inkengine.loader import load_format_rule, get_school_list
from inkengine.parser import parse_docx
from inkengine.formatter import apply_format
from inkengine.checker import check_compliance

__all__ = ['load_format_rule', 'get_school_list', 'parse_docx', 'apply_format', 'check_compliance']
