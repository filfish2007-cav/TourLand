from flask import Flask, render_template, request

app = Flask(__name__)

tours = [
    {
        "name": "Прогулянка старим Львовом",
        "city": "Львів",
        "description": "Відкрийте для себе історичні вулиці та затишні дворики міста.",
        "price": "600 грн",
        "date": "15.01.2027",
    },
    {
        "name": "Майстер-клас із гончарства",
        "city": "Київ",
        "description": "Створіть власний глиняний виріб разом із майстром.",
        "price": "850 грн",
        "date": "22.01.2027",
    },
    {
        "name": "Карпатські краєвиди",
        "city": "Яремче",
        "description": "Невеликий похід до водоспаду та оглядових майданчиків.",
        "price": "1200 грн",
        "date": "05.02.2027",
    },
    {
        "name": "Кулінарний майстер-клас",
        "city": "Одеса",
        "description": "Навчіться готувати традиційні страви українського півдня.",
        "price": "900 грн",
        "date": "14.02.2027",
    },
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/tours")
def show_tours():
    return render_template("tours.html", tours=tours)


@app.route("/booking", methods=["GET", "POST"])
def booking():
    application = None
    if request.method == "POST":
        application = {
            "name": request.form.get("name", "").strip(),
            "email": request.form.get("email", "").strip(),
            "tour": request.form.get("tour", "").strip(),
            "people": request.form.get("people", "").strip(),
        }
    return render_template("booking.html", tours=tours, application=application)


@app.route("/about")
def about():
    return render_template("index.html", is_about=True)


if __name__ == "__main__":
    app.run(debug=True)
