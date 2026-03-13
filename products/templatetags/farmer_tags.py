from django import template

register = template.Library()

@register.filter
def has_farmer(user):
    return hasattr(user, 'farmer')

@register.filter
def has_buyer(user):
    return hasattr(user, 'buyer')
