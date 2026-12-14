
# field(goods, 'title') должен выдавать 'Ковер', 'Диван для отдыха'
# field(goods, 'title', 'price') должен выдавать {'title': 'Ковер', 'price': 2000}, {'title': 'Диван для отдыха', 'price': 5300}


def field(items, *args):
    assert len(args) > 0, "Необходимо передать хотя бы одно имя поля"
    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            filtered = {
                key: item[key]
                for key in args
                if key in item and item[key] is not None
            }
            if filtered:
                yield filtered


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "price": None, "color": "black"},
        {"title": None, "price": None, "color": "red"},
        {"color": "blue"},
    ]
    print("Одно поле ('title'):", list(field(goods, "title")))
    print("Несколько полей ('title', 'price'):", list(field(goods, "title", "price")))
