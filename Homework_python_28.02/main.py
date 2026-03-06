

def bread(func):
    def decorator(*args, **kwargs):
        print("bread")
        a=func(*args, **kwargs)
        print("bread")
        return a
    return decorator

def salat(func):
    def decorator(*args, **kwargs):
        print("salat")
        a=func(*args, **kwargs)
        return a
    return decorator

def tomato(func):
    def decorator(*args, **kwargs):
        print("tomato")
        a=func(*args, **kwargs)
        return a
    return decorator

def humano_meato(func):
    def decorator(*args, **kwargs):
        print("humano meato")
        a=func(*args, **kwargs)
        return a
    return decorator




@bread
@salat
@tomato
@humano_meato
def make_sandwich():
    return
make_sandwich()