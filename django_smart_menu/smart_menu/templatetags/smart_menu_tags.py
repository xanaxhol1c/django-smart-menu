from django import template
from smart_menu.models import Menu, MenuItem

register = template.Library()

@register.inclusion_tag('smart_menu/draw_menu.html', takes_context=True)
def draw_menu(context, menu_name):
    try:
        request_path = context['request'].path
    except KeyError:
        request_path = '/'

    request_path = request_path.lstrip('/')
    menu = Menu.objects.get(name=menu_name)
    all_items = MenuItem.objects.filter(menu=menu)

    item_map = {item.pk: item for item in all_items}
    root_items = []
    active_item = None

    for item in all_items:
        item.child_items = []

        if item.parent:
            parent = item_map[item.parent_id]
            parent.child_items.append(item)
        else:
            root_items.append(item)

        if request_path.startswith(item.get_full_url()):
            if not active_item or len(item.get_full_url()) > len(active_item.get_full_url()):
                active_item = item

    expanded_items_ids = set()
    if active_item:
        expanded_items_ids.add(active_item.id)
        parent = item_map.get(active_item.parent_id)

        while parent:
            expanded_items_ids.add(parent.id)
            parent = item_map.get(parent.parent_id)
        
    return {
        'menu_items' : root_items,
        'expanded_items_ids' : expanded_items_ids, 
        'active_item' : active_item
    }