from flask import Flask, render_template, request, redirect
import json, os
from datetime import datetime
app = Flask(__name__)
DATA_FILE = "inventory.json"
# Ensure inventory.json exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)
def load_data():
    with open(DATA_FILE) as f:
        return json.load(f)
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
# ---------------- ROUTES ----------------
@app.route("/")
def index():
    return render_template("add_form.html")
@app.route("/add_record", methods=["POST"])
def add_record():
    id_no = request.form.get("id_no")
    item_name = request.form.get("item_name")
    quantity = request.form.get("quantity")
    location = request.form.get("location")
    category = request.form.get("category")
    type_ = request.form.get("type")
    notes = request.form.get("notes")
    remarks = request.form.get("remarks")
    # Auto-generate local date & time
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    records = load_data()
    records.append({
        "ID No": id_no,
        "Item Name": item_name,
        "Quantity": quantity,
        "Location": location,
        "Date": date_str,
        "Time": time_str,
        "Category": category,
        "Type": type_,
        "Notes": notes,
        "Remarks": remarks
    })
    save_data(records)
    return redirect("/records")
@app.route("/records")
def records():
    records = load_data()
    return render_template("records.html", records=records)
@app.route("/delete_record", methods=["POST"])
def delete_record():
    id_no = request.form.get("id_no")
    records = load_data()
    records = [r for r in records if r["ID No"] != id_no]
    save_data(records)
    return redirect("/records")
@app.route("/edit/<id_no>")
def edit_record(id_no):
    records = load_data()
    record = next((r for r in records if r["ID No"] == id_no), None)
    if record:
        return render_template("edit_form.html", record=record)
    return redirect("/records")
@app.route("/update_record/<id_no>", methods=["POST"])
def update_record(id_no):
    records = load_data()
    for r in records:
        if r["ID No"] == id_no:
            r["Item Name"] = request.form.get("item_name")
            r["Quantity"] = request.form.get("quantity")
            r["Location"] = request.form.get("location")
            r["Category"] = request.form.get("category")
            r["Type"] = request.form.get("type")
            r["Notes"] = request.form.get("notes")
            r["Remarks"] = request.form.get("remarks")
            # Keep original Date/Time
            break
    save_data(records)
    return redirect("/records")
# ---------------- MAIN ----------------
if __name__ == "__main__":
    app.run(debug=True)
