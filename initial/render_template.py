from flask import Flask, render_template, url_for, request, make_response, redirect

app = Flask(__name__, template_folder="templates")

@app.route("/")
def homepage():
    myValue = 5
    myText = "Hi there, How are you?"
    myList = [1,2,3,4,5,6,7]
    return render_template(template_name_or_list="index.html", list=myList, text=myText)


@app.template_filter("reverse_string")
def reverse_string(s):
    return s[::-1]

@app.template_filter("evenCase")
def evenCase(s):
    result = ""
    for index, content in enumerate(s):
        if index % 2 == 0:
            result += content.upper()
        else:
            result += content.lower()
    
    return result


@app.template_filter("repeat")
def repeat(s, times = 2):
    return s * times
        

@app.route("/adnmbdnabsndbnasd")
def others():
    return render_template(template_name_or_list="others.html")

@app.route("/redirect")
def redirect_endpoint():
    return redirect(url_for("others"))



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5555, debug=True)