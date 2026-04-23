from flask import Flask, render_template

app = Flask(__name__)

# СПИСОК СТАТЕЙ (3 статьи ПОЛНОСТЬЮ по заданию)
articles = [
    {
        'id': 1,
        'title': 'Как я начала изучать Python',
        'date': '15 апреля 2026',
        'excerpt': 'Рассказываю, с чего началось моё знакомство с Python. Первые шаги, полезные ресурсы и советы для новичков.',
        'content': 'Всё началось с курса на Stepik. Я смотрела видео, делала задачки, и постепенно Python стал моим любимым языком. Первая программа "Hello, World!" вызвала улыбку, а когда получилось сделать калькулятор — я поняла, что это моё! Сейчас я уже пишу веб-приложения на Flask и не представляю жизни без программирования.'
    },
    {
        'id': 2,
        'title': 'Flask vs Django: что выбрать новичку',
        'date': '18 апреля 2026',
        'excerpt': 'Сравниваю два популярных фреймворка для веб-разработки на Python. Плюсы и минусы, мой личный опыт.',
        'content': 'Flask — это микрофреймворк. Он простой, гибкий и идеально подходит для начала изучения веб-разработки. Django — это "всё включено", но он сложнее для старта. Мой совет: начни с Flask, чтобы понять основы маршрутизации и шаблонов, а потом пробуй Django для больших проектов.'
    },
    {
        'id': 3,
        'title': 'Мои любимые ресурсы для изучения IT',
        'date': '20 апреля 2026',
        'excerpt': 'Собрала список бесплатных и платных курсов, книг и YouTube-каналов, которые реально помогают учиться.',
        'content': '1. Stepik — отличные бесплатные курсы по Python. 2. YouTube — каналы Тимофея Хирьянова и selfedu. 3. Хабр — читаю статьи других разработчиков. 4. Codecademy — интерактивные уроки на английском. 5. Книги: "Автоматизация рутинных задач с помощью Python" и "Грокаем алгоритмы".'
    }
]

@app.route('/')
def index():
    return render_template('index.html', articles=articles)

@app.route('/article/<int:article_id>')
def show_article(article_id):
    article = None
    for a in articles:
        if a['id'] == article_id:
            article = a
            break
    
    if article is None:
        return "<h1>Статья не найдена</h1><a href='/'>Вернуться на главную</a>", 404
    
    return render_template('article.html', article=article)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)