from flask import Flask

app = Flask(_name_)

@app.route("/")
def home():
  return "Hello Student! Python Docker Container executed successfully"
if _name_ == "_main_":
  app.run(host="0.0.0.0",port=500)
