def cache(func):
    cached_results = {}
    def wrapper(*args):
        if args in cached_results:
            # print(f"Возвращаем данные из кеша {args}")
            return cached_results[args]

        # print(f"данные функции {args}")
        result = func(*args)
        cached_results[args] = result
        return result
    return wrapper
@cache
def foo(a,b):
    print("превед")
    return a+b
print(foo(2,3))
print(foo(2,4))
print(foo(2,4))