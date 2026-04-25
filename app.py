from flask import Flask,request,Response
from flask_cors import CORS

app = Flask(__name__)

CORS(app, origins=["http://localhost:4200"])

@app.route("/generate", methods=["POST"])
def generateRobot():
    data = request.get_json()
    robot_data = []
    useragent = data.get("useragent")
    allow = data.get("allow", [])
    disallow = data.get("disallow", [])
    sitemap = data.get("sitemap")

    robot_data.append(f"User-agent : {useragent}")

    if disallow:
        for urls in disallow:
            robot_data.append(f"Disallow : {urls}")
    else:
        robot_data.append(f"Disallow : ")

    if allow:
        for urls in allow:
            robot_data.append(f"Allow : {urls}")
    else:
        robot_data.append(f"Allow : ")

    robot_data.append("")

    robot_data.append(f"Sitemap : {sitemap}")

    robot_txt = "\n".join(robot_data) #bcz by defauly flask give response in one line

    return Response(
        robot_txt,
        mimetype = "text/plain",
        headers = {
            "Content-Disposition": "attachment;filename=robots.txt"
        }
    )

if __name__=="__main__":
    app.run(debug=True ,port=8000)