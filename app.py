from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# --- Simple In-Memory Data (temporary database) ---
equipment = [
    {"name": "Laptop 01", "serial": "LTP001", "team": "IT Support", "location": "Office"},
    {"name": "CNC Machine", "serial": "CNC998", "team": "Mechanical", "location": "Workshop"}
]

teams = ["IT Support", "Mechanical", "Electrical"]
requests_list = []


@app.route("/")
def home():
    return render_template("index.html", requests=requests_list)


@app.route("/equipment")
def equip():
    return render_template("equipment.html", equipment=equipment)


@app.route("/teams")
def show_teams():
    return render_template("teams.html", teams=teams)


@app.route("/add-request", methods=["GET", "POST"])
def add_request():
    if request.method == "POST":
        subject = request.form["subject"]
        equip_name = request.form["equipment"]
        req_type = request.form["type"]
        scheduled = request.form["date"]

        # Auto fill the team based on equipment
        match = next((e for e in equipment if e["name"] == equip_name), None)
        team = match["team"] if match else "Unassigned"

        requests_list.append({
            "subject": subject,
            "equipment": equip_name,
            "team": team,
            "type": req_type,
            "date": scheduled,
            "status": "New"
        })

        return redirect("/")
    
    return render_template("add_request.html", equipment=equipment)


@app.route("/update/<int:index>/<string:state>")
def update_state(index, state):
    requests_list[index]["status"] = state
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
