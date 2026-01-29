from flask import Flask, render_template, request # pyright: ignore[reportMissingModuleSource]
from flask_restful import Resource, Api # pyright: ignore[reportMissingModuleSource]
from main import run_jury

app = Flask(__name__)
api = Api(app)

@app.get("/")
def index():
    return render_template("index.html")

class Jury(Resource):
    def get(self):
        prompt = request.args.get("prompt")
        return {"members": run_jury(prompt)}

api.add_resource(Jury, "/jury")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)