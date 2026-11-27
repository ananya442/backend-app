from flask import Flask,jsonify
app=Flask(_name_)
@app.route("/")
def home():
    return jsonify({
        "name":"My application",
        "backend":"python Flask"
    })
if _name=="main_":
    app.run(debug=True)