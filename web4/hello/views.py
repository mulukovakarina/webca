from django.shortcuts import render


# Главная страница сайта
def home(request):
    return render(request, "home.html")


# Страница «О нас»
def about(request):
    context = {
        "phone": "7-999-999-9999"
    }
    return render(request, "about.html", context)


# Страница с информацией о математике
def math(request):
    return render(request, "math.html")


# Страница со списком заданий
def tasks(request):
    return render(request, "tasks.html")


# Страница калькулятора дискриминанта
def disc_page(request):
    context = {
        "a": "",
        "b": "",
        "c": "",
        "result": None
    }
    return render(request, "index.html", context)


# Расчёт дискриминанта после отправки формы
def calc_discriminant(request):
    if request.method == "POST":
        a = request.POST.get("a", "")
        b = request.POST.get("b", "")
        c = request.POST.get("c", "")

        # Пробуем перевести введённые значения в числа
        try:
            a_number = float(a)
            b_number = float(b)
            c_number = float(c)

            # Формула дискриминанта: D = b^2 - 4ac
            result = b_number ** 2 - 4 * a_number * c_number
            error = ""
        except ValueError:
            result = None
            error = "Пожалуйста, введите числа во все поля."

        # Возвращаем страницу с формой и результатом
        context = {
            "a": a,
            "b": b,
            "c": c,
            "result": result,
            "error": error
        }
        return render(request, "index.html", context)

    return disc_page(request)


# Страница калькулятора суммы
def sum_page(request):
    context = {
        "num1": "",
        "num2": "",
        "result": None
    }
    return render(request, "sum.html", context)


# Сложение двух чисел после отправки формы
def calc_sum(request):
    if request.method == "POST":
        num1 = request.POST.get("num1", "")
        num2 = request.POST.get("num2", "")

        try:
            first_number = float(num1)
            second_number = float(num2)
            result = first_number + second_number
            error = ""
        except ValueError:
            result = None
            error = "Пожалуйста, введите два числа."

        context = {
            "num1": num1,
            "num2": num2,
            "result": result,
            "error": error
        }
        return render(request, "sum.html", context)

    return sum_page(request)


# Страница с заданием по теории вероятностей
def probability(request):
    return render(request, "probability.html")


# Страница с заданием на проценты
def percent(request):
    return render(request, "percent.html")
