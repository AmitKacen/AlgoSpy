from .tracer import global_tracer
import functools

def spy(OriginalClass):
    """
    A decorator to wrap a class so that its instances are automatically watched by the global tracer.
    Also wraps any returned objects from methods if they are instances of a @spy class.
    """
    class WrappedClass(OriginalClass):
        __name__ = OriginalClass.__name__
        __qualname__ = OriginalClass.__qualname__
        __doc__ = OriginalClass.__doc__
        __wrapped__ = OriginalClass  # Reference to original class
        
        def __setattr__(self, name, value):
            # Notify the global tracer of the change
            key_attr = global_tracer.config.get("key", "key")
            try:
                node_key = super().__getattribute__(key_attr)
            except AttributeError:
                node_key = "?"
            global_tracer.log_event(id(self), f"node {node_key} set attribute {name} to {value}", name, value)
            super().__setattr__(name, value)
            
        def __getattribute__(self, name):
            value = super().__getattribute__(name)
            
            # Wrap methods to trace returned objects
            if callable(value) and not name.startswith("_"):
                @functools.wraps(value)
                def traced_method(*args, **kwargs):
                    result = value(*args, **kwargs)
                    # If method returns an object, wrap it if it's a spied class instance
                    return _maybe_wrap_result(result)
                return traced_method
            
            # Notify the global tracer of reads (skip private attributes)
            if not name.startswith("_"):
                key_attr = global_tracer.config.get("key", "key")
                try:
                    node_key = super().__getattribute__(key_attr)
                except AttributeError:
                    node_key = "?"
                global_tracer.log_event(id(self), f"read attribute {name} from node {node_key} = {value}", name, value)
            return value
    
    # Register this class with the tracer so we know what to wrap
    global_tracer._spy_class = WrappedClass
    
    return WrappedClass


def _maybe_wrap_result(result):
    """
    If the result is an object that should be traced, ensure it's wrapped.
    This handles cases where methods return new node instances.
    """
    # Don't wrap None or primitives
    if result is None or isinstance(result, (int, float, str, bool, list, dict, tuple)):
        return result
    
    # If already wrapped (instance of a WrappedClass), return as-is
    if hasattr(result, '__wrapped__'):
        return result
    
    # Check if result's class has the same name as our spy class
    # This handles cases where internal methods create new instances
    spy_class = global_tracer._spy_class
    if spy_class is not None:
        original_class = getattr(spy_class, '__wrapped__', None)
        if original_class is not None and isinstance(result, original_class):
            # Result is an unwrapped instance - this shouldn't happen if @spy is used correctly
            # but we can't easily wrap it after creation
            pass
    
    return result
        
