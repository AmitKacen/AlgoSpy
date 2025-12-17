import json
import time
from .serializer import serialize_forest, DEFAULT_CONFIG


class Tracer:
    _instance = None
    def __new__(cls, *args, **kwargs):
        # Singleton Pattern: Ensures only one Tracer exists in the entire program
        if cls._instance is None:
            cls._instance = super(Tracer, cls).__new__(cls)
            cls._instance.history = []
            cls._instance.watched_objects = None
            cls._instance._locking = False  # Prevent recursive logging
            cls._instance.config = DEFAULT_CONFIG.copy()  # User-configurable
            cls._instance._spy_class = None  # Reference to the @spy wrapped class
        return cls._instance
    
    def configure(self, root="root", key="key", left="left", right="right", parent="parent"):
        """
        Configure the structure attribute names for your data structure.
        
        Args:
            root: Attribute name for the root/head pointer (default: "root")
            key: Attribute name for the node's value/key (default: "key")
            left: Attribute name for left child (default: "left")
            right: Attribute name for right child (default: "right")
            parent: Attribute name for parent pointer (default: "parent")
        
        Example:
            # For a linked list:
            tracer.configure(root="head", key="data", left="next", right=None, parent="prev")
            
            # For a tree with different naming:
            tracer.configure(root="root_node", key="value", left="left_child", right="right_child")
        """
        self.config = {
            "root": root,
            "key": key,
            "left": left,
            "right": right,
            "parent": parent
        }
        
    def watch(self, obj):
        self.watched_objects = obj
        self.snapshots("INITIAL STATE")
        
    def log_event(self, node_id, action, attr, value):
        """
        Called by the @spy decorator whenever a change happens.
        """
        # Skip logging if nothing is being watched yet
        if self.watched_objects is None:
            return
        
        # Prevent infinite recursion
        if self._locking:
            return
        
        self._locking = True
        try:
            snapshot = self.snapshots(f"After writing {attr}")
            # 1. Record the action
            event = {
                "node": node_id,
                "action": action,
                "snapshot": snapshot
            }

                
            self.history.append(event)
        finally:
            self._locking = False

        # 2. Trigger a Snapshot (Only on WRITEs)
        # We don't need to snapshot just because someone 'looked' at a node (Read)

    def snapshots(self, label):
        if self.watched_objects is None:
            raise ValueError("No object is being watched. Call watch(obj) first.")
        
        # 1. Take the picture using our new Serializer
        current_state = serialize_forest(self.watched_objects, self.config)

        return current_state
        
    def export(self, filename="tree_data.js"):
        """
        Saves the history to a JavaScript file for the frontend.
        """
        json_data = json.dumps(self.history, default=str, indent=2)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"const TREE_HISTORY = {json_data};")
        print(f"✅ Visualization exported to {filename}")  
        
        
global_tracer = Tracer()
        
        
        

        
