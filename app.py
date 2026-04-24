from flask import Flask,request,jsonify

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generateRobot():
    data = request.get_json()

    useragent = data.get("useragent")
    allow = data.get("allow", [])
    disallow = data.get("disallow", [])
    sitemap = data.get("sitemap")

    return jsonify({
        "useragent": useragent,
        "allow" : allow,
        "disallow" : disallow,
        "sitemap" : sitemap
    })

if __name__=="__main__":
    app.run(debug=True)