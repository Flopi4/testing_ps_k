# Автоматизація запуску тестів через GitHub Actions

![Python application](https://github.com/Flopi4/testing_ps_k/actions/workflows/python-application.yml/badge.svg)
![Manual workflow](https://github.com/Flopi4/testing_ps_k/actions/workflows/manual.yml/badge.svg)
![Scheduled workflow](https://github.com/Flopi4/testing_ps_k/actions/workflows/scheduled.yml/badge.svg)
![Multiple jobs](https://github.com/Flopi4/testing_ps_k/actions/workflows/jobs.yml/badge.svg)

**Тема:** Автоматизація запуску тестів через GitHub Actions

**Мета роботи:** Ознайомитися з GitHub Actions, навчитися створювати workflow із шаблону та вручну у файлі yml, налаштовувати ручний запуск із параметром і запуск за розкладом (cron), створювати кілька workflow та завдань (jobs), використовувати умови `if`, додавати бейджі статусу.

## Виконання роботи

Файли workflow лежать у корені репозиторію в `.github/workflows/`:
[python-application.yml](../.github/workflows/python-application.yml),
[manual.yml](../.github/workflows/manual.yml),
[scheduled.yml](../.github/workflows/scheduled.yml),
[jobs.yml](../.github/workflows/jobs.yml).

### Завдання 1. Підготовка програми та тестів

1. Створили програму [lab.py](lab.py) із функціями `add`, `divide`, `factorial`, `is_even` та функцією `main`.
2. Написали 15 тестів у [test_lab.py](test_lab.py) (pytest, `parametrize`, перевірка винятків, `capsys`).
3. Локально запустили програму та тести, усі тести пройшли.

![Запуск lab.py](pictures/01_local_lab.png)

![Запуск pytest](pictures/02_local_pytest.png)

### Завдання 2. Workflow із шаблону

1. У вкладці Actions знайшли шаблон **Python application** і натиснули Configure.
2. Ознайомилися з кроками шаблону: checkout, налаштування Python, встановлення залежностей, перевірка flake8, запуск pytest. Файл назвали `python-application.yml`.
3. Закомітили файл, у вкладці Actions з'явився новий workflow.

![Шаблон Python application](pictures/03_template_workflow.png)

![Новий workflow у вкладці Actions](pictures/04_actions_new_workflow.png)

### Завдання 3. Редагування workflow

1. Додали крок `Run Python`, що запускає `python lab.py`.
2. Додали `working-directory: 05_github_actions`, оскільки код лежить у підпапці.
3. Workflow успішно виконався, у логах кроку `Run Python` видно вивід програми.

![Успішний запуск Python application](pictures/05_python_app_run.png)

### Завдання 4. Ручний запуск із вхідним параметром

1. У [manual.yml](../.github/workflows/manual.yml) додали тригер `workflow_dispatch` із параметром `name` (значення за замовчуванням `Executer`).
2. Запустили workflow вручну, передавши власне ім'я.

![Форма Run workflow із параметром](pictures/06_manual_inputs.png)

### Завдання 5. Умови `if`

1. Крок `Send greeting` виконується лише коли `name` не дорівнює `Executer`.
2. Крок `Greeting skipped notice` виконується лише коли `name` дорівнює `Executer`.
3. Запустили workflow з іменем (привітання виконано) та зі значенням за замовчуванням (крок пропущено).

![Привітання виконано](pictures/07_manual_greeting.png)

![Крок пропущено](pictures/08_manual_skipped.png)

### Завдання 6. Запуск за розкладом (cron)

1. У [scheduled.yml](../.github/workflows/scheduled.yml) задали `cron: "0 10 * * 5"`: щоп'ятниці о 10:00 UTC (12:00 за київським часом узимку).
2. Workflow виконався за розкладом один раз, після чого його вимкнули (Disable workflow), щоб не витрачати безкоштовні хвилини.

![Файл із cron](pictures/09_scheduled_cron.png)

![Запуск за розкладом](pictures/10_scheduled_run.png)

### Завдання 7. Кілька workflow та завдань

1. Створили кілька файлів у `.github/workflows/` із різними значеннями `name`; кожен є окремим workflow.
2. У [jobs.yml](../.github/workflows/jobs.yml) описали три завдання: `name_one`, `name_two` та `name_three` (запускає тести, залежить від перших двох через `needs`).
3. Запустили workflow, усі завдання виконались. Також запустили з вимкненим параметром `run_third`, третє завдання пропущено через умову `if`.

![Усі workflow у вкладці Actions](pictures/11_actions_workflows.png)

![Три завдання виконано](pictures/12_jobs_run.png)

![Третє завдання пропущено](pictures/13_jobs_skipped.png)

### Завдання 8. Бейджі статусів

1. Отримали Markdown-код бейджів статусу для кожного workflow і додали його в першу стрічку кореневого `README.md` репозиторію.
2. На головній сторінці репозиторію відображаються статуси workflow.

![Бейджі на головній сторінці](pictures/14_badges.png)

## Висновок

* ❓ **Що зроблено в роботі:** створено програму з 15 тестами та налаштовано чотири workflow у GitHub Actions: з шаблону, з ручним запуском і параметром, із запуском за cron, з кількома завданнями та умовами `if`. Додано бейджі статусів.
* ❓ **Чи досягнуто мети роботи:** так, мету досягнуто.
* ❓ **Які нові знання отримано:** структура yml-файлу workflow (`on`, `jobs`, `steps`, `runs-on`), тригери `push`, `workflow_dispatch` та `schedule`, передача вхідних параметрів, умови `if`, залежності між завданнями через `needs`, `working-directory`, формат cron (час у UTC) та бейджі статусів.
* ❓ **Чи вдалось відповісти на всі питання, задані в ході роботи:** так.
* ❓ **Чи вдалося виконати всі завдання:** так, усі основні завдання, позначені ⭐.
* ❓ **Чи виникли складності у виконанні завдання:** так. Cron працює в часі UTC, тому довелося враховувати різницю з київським часом. Код лежить у підпапці, тому для кроків потрібен `working-directory`. Файли workflow мають бути саме в `.github/workflows/` у корені репозиторію, а не в папці роботи.
* ❓ **Чи подобається такий формат здачі роботи (Feedback):** так, формат подобається. Результат запуску видно прямо в репозиторії, а посилання на папку з README зручно здавати в Classroom.
* ❓ **Побажання для покращення (Suggestions):** додати в умову актуальні версії actions та приклад workflow для коду в підпапці.
