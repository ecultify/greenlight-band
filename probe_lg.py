import inspect, importlib
try:
    a = importlib.import_module("band.adapters.langgraph")
    print("EXPORTS:", [x for x in dir(a) if not x.startswith("_")])
    for n in dir(a):
        if "adapter" in n.lower() or "langgraph" in n.lower():
            obj = getattr(a, n)
            try: print("SIG", n, inspect.signature(obj.__init__ if isinstance(obj, type) else obj))
            except Exception as e: print("noSig", n, e)
except Exception as e:
    import band.adapters as A
    print("no langgraph module:", e)
    print("ADAPTERS PKG:", [x for x in dir(A) if not x.startswith("_")])
