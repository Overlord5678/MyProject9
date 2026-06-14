from flask import Flask,redirect
app=Flask(__name__)

writers={
    "Hemingway":{
        "name":"Ернест Гемінгвей",
        "bio":"Американський письменник,лауреат Нобелівської премії",
        "books":{
            "Old_Man_and_Sea":"Старий і море",
            "Sun_Also_Rises":"Фієста.І сонце сходить"
        }
    },
    "Shakespeare":{
        "name":"Вільям Шекспір",
        "bio":"Англійський драматург і поет",
        "books":{
            "Hamlet":"Гамлет",
            "Romeo_and_Juliet":"Ромео і Джульєтта"
        }
    }
}

top_books=[
    "Старий і море-Ернест Гемінгвей",
    "Гамлет-Вільям Шекспір",
    "По кому подзвін-Ернест Гемінгвей"
]

@app.route('/')
def home():
    return '<h1> Головна </h1> <p> Ласкаво просимо </p> <a href="/writers"> Письменники </a> | <a href="/books"> Топ книг </a>'

@app.route('/writers')
def writers_list():
    html='<h1> Письменники </h1> <ul>'
    for key in writers:
        html=html+'<li> <a href="/writers/'+key+'">'+writers[key]["name"]+'</a> </li>'
    html=html+'</ul>'
    return html

@app.route('/books')
def books_top():
    html='<h1> Топ найкращих книг </h1> <ol>'
    i=1
    for book in top_books:
        html=html+'<li> <a href="/books/'+str(i)+'">'+book+'</a> </li>'
        i=i+1
    html=html+'</ol>'
    return html

@app.route('/writers/<name>')
def writer_page(name):
    if name in writers:
        w=writers[name]
        html='<h1>'+w["name"]+'</h1> <p>'+w["bio"]+'</p> <h2> Книги- </h2> <ul>'
        for book_key in w["books"]:
            book_title=w["books"][book_key]
            html=html+'<li> <a href="/writers/'+name+'/'+book_key+'">'+book_title+'</a> </li>'
        html=html+'</ul> <a href="/writers"> Назад до списку </a>'
        return html
    else:
        return redirect('/writers')

@app.route('/books/<int:pos>')
def book_page(pos):
    if pos >= 1 and pos <= len( top_books ):
        return '<h1> Книга номер'+str(pos)+'</h1> <p>'+top_books[pos-1]+'</p> <a href="/books"> Назад до топу </a>'
    else:
        return redirect('/books')

@app.route('/writers/<writer_name>/<book_key>')
def writer_book(writer_name,book_key):
    if writer_name in writers:
        writer=writers[writer_name]
        if book_key in writer["books"]:
            book_title=writer["books"][book_key]
            return '<h1>'+book_title+'</h1> <p> Автор- '+writer["name"]+'</p> <a href="/writers/'+writer_name+'"> Назад до сторінки письменника </a>'
        else:
            return redirect('/writers/'+writer_name)
    else:
        return redirect('/writers')

if __name__=='__main__':
    app.run( port=8000,debug=True )