from flask import Flask,request,render_template

app=Flask(__name__)

@app.route("/")
def home():
    return render_template ("index.html")

@app.route("/add")
def add():
    return render_template("add.html")


@app.route('/submit', methods=['POST'])   
def submit_expense():
    name = request.form.get('Expense_name')
    amount = request.form.get('Amount')
    category  = request.form.get('Category')
    date  = request.form.get('Date')

    print("Entered expenses ")
    print(f"name:{name}")
    print(f"amount:{amount}")
    print(f"category:{category}")
    print(f"date:{date}")
    return "Expense received successfully!"
if __name__=="__main__":
    app.run(debug=True)
