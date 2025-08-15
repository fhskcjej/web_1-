from datetime import datetime
# Для генерации ответа
from django.http import HttpResponse  # Способ №1 (Явно записываем HTML код внутрь)
from django.http import HttpResponseRedirect  # Способ №2 (Указываем маршрут по которому будет взята HTML)
from django.shortcuts import render  # Способ №3 (используя файлы шаблонов с HTML кодом)


# Метод обработки "Главная страница"
def index(request):
    # <a href="ССЫЛКУ">НАЗВАНИЕ</a>
    # (Вариант №1) Подключение Bootstrap (Через CDN)
    # html = '<html><head><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous"><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script></head></html>'
    # (Вариант №2) Подключение Bootstrap (Через STATIC FILE)
    css = '<link rel="stylesheet" href="static/bootstrap.min.css">'
    js = '<script src="static/bootstrap.bundle.min.js"></script>'

    body = "<h2>Главная страница</h2>"
    # Меню сайта (основное)
    body += "<a class='btn btn-danger' href='/about'>О себе</a> "
    body += "<a class='mx-1 btn btn-danger' href='/contact'>Контакты</a> "
    body += "<a class='btn btn-danger' href='/tags'>Jinja2 Теги</a><br><br>"
    # Меню сайта (переходы)
    body += "<a style='text-decoration: none;' href='/products/10/Nokia'>Продукты (Способ №1)</a> <i>/products/10/Nokia</i> <br>"
    body += "<a style='text-decoration: none;' href='/products?product_id=8&name=Samsung'>Продукты (Способ №2)</a> <i>/products?product_id=8&name=Samsung</i><br>"
    body += "<a style='text-decoration: none;' href='/products/6?name=LG'>Продукты (Способ №3)</a> <i>/products/6?name=LG</i><br>"

    css_bg = 'background-image: url(static/background.jpg);'
    html = '<html><head>{}{}</head><body style="{}">{}</body></html>'.format(css, js, css_bg, body)

    return HttpResponse(html)  # Способ №1


# Метод обработки "Контакты"
def contact(request):
    # --- ВАЖНЫЕ МОМЕНТЫ ---
    # context - Переменная для передачи данных [Python] в [HTML шаблон]
    # Тип данных переменной "context" - это всегда словарь "dict"
    # Название [Ключей словаря] это будущие названия [Переменных в HTML]

    # Передаваемые данные для шаблона
    number = "+375(29)999-99-99"
    time = datetime.now()
    names = ["Осипов Егор", "Воробьева Рената", "Вивьен Энди"]

    context = {"number": number, "time": time, "names": names}
    return render(request, "contact.html", context=context)  # Способ №3


# Метод обработки "О нас"
def about(request):
    return HttpResponseRedirect("contact")   # Способ №2


# Метод обработки "Страницы продуктов №1"
# [Способ 1. Передача ДАННЫХ через [интернет-адрес]
# Пример URL: http://127.0.0.1:8000/products/10/Nokia
def product_1(request, product_id, name):
    return HttpResponse("<h2>Продукт №{}. Название: {}</h2>".format(product_id, name))


# Метод обработки "Страницы продуктов №2"
# [Способ 2. Передача ДАННЫХ [по строке запроса]
# Пример URL: http://127.0.0.1:8000/products?product_id=8
def product_2(request):
    product_id = request.GET.get("product_id", "-")
    name = request.GET.get("name", "-")
    return HttpResponse("<h2>Продукт №{}. Название: {}</h2>".format(product_id, name))


# Метод обработки "Страницы продуктов №3"
# [Способ 3. Способ 1 + Способ 2]
# Пример URL: http://127.0.0.1:8000/products/6?name=LG
def product_3(request, product_id):
    name = request.GET.get("name", "-")
    return HttpResponse("<h2>Продукт №{}. Название: {}</h2>".format(product_id, name))