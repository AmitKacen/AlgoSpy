DEFAULT_CONFIG = {
    "left": "left",
    "right": "right",
    "parent": "parent",
    "key": "key",
    "root": "root"
}

def serialize_forest(tree, config = DEFAULT_CONFIG, registered_nodes_dict = {}):
    subtrees = []
    root_node = getattr(tree, config["root"], None)
    # Track IDs we have successfully serialized
    visited_ids = set()

    # 1. Serialize Main Tree (Always try to serialize root, even if not registered)
    if root_node is not None:
        main_tree = serialize_tree(root_node, config, visited_ids)
        if main_tree:
            subtrees.append(main_tree)

    
    
    # 2. Serialize Floating Nodes
    # Only process nodes that are registered BUT were not found in the main tree
    for node_id, node in list(registered_nodes_dict.items()):
        # If we haven't visited this node yet, it's a floating tree
        if id(node) not in visited_ids:
            floating_tree = serialize_tree(node, config, visited_ids)
            if floating_tree:
                subtrees.append(floating_tree)
    

    return subtrees

def serialize_tree(node, config, visited_ids):
    if node is None:
        return None

    node_id = id(node)
    
    # CYCLE DETECTION: If we've already serialized this node in this snapshot, stop.
    if node_id in visited_ids:
        return None
    
    # Mark as visited
    visited_ids.add(node_id)
    
    try:
        key = getattr(node, config["key"])
    except AttributeError:
        key = "???"
    ## TODO: unwarp proxies from children?
    node_left = getattr(node, config["left"], None)
    node_right = getattr(node, config["right"], None)
    
    node_parent = getattr(node, config["parent"], None)
    parent_id=None
    if node_parent is not None:
        node_parent = node_parent
        parent_id = id(node_parent)
    
    # Collect all attributes of the node (excluding left, right, parent, key which we handle separately)
    skip_attrs = {config["left"], config["right"], config["parent"], config["key"], "__dict__", "__class__", "__module__", "__weakref__", "__doc__"}
    attributes = {}
    for attr_name in dir(node):
        # Skip private/magic attributes and the ones we already handle
        if attr_name.startswith("_") or attr_name in skip_attrs:
            continue
        try:
            attr_value = getattr(node, attr_name)
            # Skip methods/callables
            if callable(attr_value):
                continue
            # Handle basic types
            if isinstance(attr_value, (int, float, str, bool, type(None))):
                attributes[attr_name] = attr_value
            else:
                # For complex objects, just store their string representation
                attributes[attr_name] = str(attr_value)
        except Exception:
            pass  # Skip attributes that can't be accessed
    
    return {
        "id": node_id, # This is an INT, the JS fix above handles it.
        "name": str(key),
        "children": [
            serialize_tree(node_left, config, visited_ids),
            serialize_tree(node_right, config, visited_ids)
        ],
        "parent": parent_id,
        "attributes": attributes
    }