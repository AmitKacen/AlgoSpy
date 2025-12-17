from .core import spy
from .tracer import global_tracer

# Create a helper function for the user to export data easily
def export(filename="viz_data.js"):
    global_tracer.export(filename)

# Create a helper for the user to watch their object
def watch(obj):
    global_tracer.watch(obj)

def configure(root="root", key="key", left="left", right="right", parent="parent"):
    """
    Configure the structure attribute names for your data structure.
    
    Args:
        root: Attribute name for the root/head pointer (default: "root")
        key: Attribute name for the node's value/key (default: "key")
        left: Attribute name for left child (default: "left")
        right: Attribute name for right child (default: "right")
        parent: Attribute name for parent pointer (default: "parent")
    
    Examples:
        # Default tree:
        configure()  # Uses root, key, left, right, parent
        
        # Linked list:
        configure(root="head", key="data", left="next", right=None, parent="prev")
        
        # Binary tree with different naming:
        configure(root="root_node", key="value", left="left_child", right="right_child")
        
        # Graph adjacency (single direction):
        configure(root="start", key="id", left="neighbors", right=None)
    """
    global_tracer.configure(root=root, key=key, left=left, right=right, parent=parent)
