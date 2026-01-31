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
        num_members = request.args.get("num_members", type=int) or 3
        num_iters = request.args.get("num_iters", type=int) or 2
        return {"result": run_jury(num_members, num_iters)}

api.add_resource(Jury, "/jury")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True, use_reloader=False)