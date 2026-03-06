

def bread(func):
    def decorator(*args, **kwargs):
        a="bread\n"+func(*args, **kwargs)+"bread"
        return a
    return decorator

def salat(func):
    def decorator(*args, **kwargs):
        a="salat\n"+func(*args, **kwargs)
        return a
    return decorator

def tomato(func):
    def decorator(*args, **kwargs):
        a="tomato\n"+func(*args, **kwargs)
        return a
    return decorator

def humano_meato(func):
    def decorator(*args, **kwargs):
        a="homano meato\n"+func(*args, **kwargs)
        return a
    return decorator

                                                                                                                       


@bread
@salat
@tomato
@humano_meato
def make_sandwich():
    return ""
print(make_sandwich())