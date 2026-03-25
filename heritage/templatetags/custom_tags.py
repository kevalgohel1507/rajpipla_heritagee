from django import template

register = template.Library()

@register.filter
def truncatewords_html(value, arg):
    """
    Truncates HTML after a certain number of words.
    """
    try:
        length = int(arg)
    except ValueError:
        return value
    
    from django.utils.text import Truncator
    from django.utils.html import strip_tags
    
    # Strip tags, truncate, then return the truncated HTML
    return Truncator(strip_tags(value)).words(length, html=True)