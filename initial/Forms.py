from flask import Flask, request, render_template, jsonify, Response, send_from_directory
import os, uuid
import pandas as pd

# Starting the app instance
app = Flask(__name__, template_folder="templates", static_folder="static", static_url_path="/")


@app.route('/', methods=["GET", "POST"])
def homepage():
    if request.method == "GET":
        return render_template(template_name_or_list="forms.html")
    elif request.method == "POST":
        if "name" in request.form.keys() and "email" in request.form.keys():
            name = request.form.get("name")
            email = request.form.get("email")
            return jsonify({"success": True, 
            "content":{
                "message": f"Hello {name}, your email is {email}"
            }}), 201
        return "No name or email", 400
    return "Method not allowed", 405

@app.route("/handle_files", methods=["POST"])
def handle_files():
    if "file" in request.files.keys():
        file = request.files.get("file")
        if file and file.filename:
            # Check if the file is an image
            if file.content_type and file.content_type.startswith("image/"):
                # Read the file data
                file_data = file.read()
                # Returning the file
                response = Response(file_data, mimetype=file.content_type)
                response.headers["Content-Disposition"] = f"attachment; filename={file.filename}"
                return response, 200
            elif file.content_type and file.content_type.startswith("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"):
                df = pd.read_excel(file)
                return df.to_html(), 200
            elif file.content_type and file.content_type.startswith("text/csv"):
                file_data = file.read()
                df = pd.read_csv(file_data)
                return df.to_html(), 200
            else:
                return "Invalid file", 400
            
        return "Invalid file", 400
    return "No file uploaded", 400


# Storing files in Downloads folder 
@app.route("/save_for_downloads", methods=["POST"])
def save_for_downloads():
    if "file" in request.files.keys():
        file = request.files["file"]
        if file.content_type and file.content_type.startswith("image/"):
            if not os.path.exists("Downloads"):
                # Creating the Downloads Directory
                os.mkdir("Downloads")
            
            # Giving the file a unique ID
            if file.filename:
                file_extension = os.path.splitext(file.filename)[1]
                file_name = f"{uuid.uuid4()}{file_extension}"
                file_path = os.path.join("Downloads", file_name)
                file.save(file_path)
                return render_template(template_name_or_list="download.html", filename=file_name), 200
        return "Invalid file type", 400
    return "File Key Error", 404
    

# Serving the file for download
@app.route("/download_file/<filename>")
def download_file(filename):
    return send_from_directory(directory="Downloads", path=filename, as_attachment=True, download_name=filename)



# Getting JSON data
@app.route("/handle_json", methods=["POST"])
def handle_json():
    if request.json and "name" in request.json and "email" in request.json:
        name = request.json['name']
        email = request.json['email']
        data = {
            "success": True,
            "message": f"Received data for {name} ({email})."
        }
        return jsonify(data), 200
    
    return jsonify({"success": False, "message": "Invalid or missing JSON data."}), 400




if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
        