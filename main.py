import os
import requests
from flask_cors import CORS
from dotenv import load_dotenv
from flask import Flask, request, abort, jsonify

print("Hello World")

load_dotenv()

app = Flask(__name__)

CORS(app, 
	 resources={r"/api/*": {"origins": ["https://amsys.wasmer.app","https://amsys-2.wasmer.app"]}},
	 methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
	 allow_headers=["Content-Type", "Authorization"]
)

@app.route("/api/<path:db_path>", methods=["GET"])
def get_value(db_path):
	db_url = "https://es-attendancesystem-default-rtdb.asia-southeast1.firebasedatabase.app/"
	secret = os.environ["FB_DATABASE_SECRET"]
	response = requests.get(
		f"{db_url}{db_path}.json",
		params={ "auth": secret },
		timeout=10
	)
	response.raise_for_status()
	return response.json()

@app.route("/api/<path:db_path>", methods=["PUT"])
def change_value(db_path):
	db_url = "https://es-attendancesystem-default-rtdb.asia-southeast1.firebasedatabase.app/"
	secret = os.environ["FB_DATABASE_SECRET"]
	data = request.get_data(as_text=True)
	if data is None:
		abort(400, "Expected a request body")
	response = requests.put(
		f"{db_url}{db_path}.json",
		params={ "auth": secret },
		json=data,
		timeout=10
	)
	response.raise_for_status()
	return response.json(), 200

@app.route("/api/<path:db_path>", methods=["DELETE"])
def delete_path(db_path):
	db_url = "https://es-attendancesystem-default-rtdb.asia-southeast1.firebasedatabase.app/"
	secret = os.environ["FB_DATABASE_SECRET"]
	response = requests.delete(
		f"{db_url}{db_path}.json",
		params={ "auth": secret },
		timeout=10
	)
	response.raise_for_status()
	return { "deleted": True }, 200

@app.route("/api/login", methods=["POST"])
def confirm_pin():
	data = request.get_data(as_text=True)
	if data is None:
		abort(400, "Expected a request body")
	elif data == "38566849":
		return jsonify({
			"success": True, 
			"email": "carlangelo.suasola@ustp.edu.ph",
			"teacher": "Engr. Carl Angelo Suasola"
		})
	elif data == "14426579":
		return jsonify({
			"success": True, 
			"email": "sprinztsiemaye.garrucha@ustp.edu.ph",
			"teacher": "Engr. Sprinztsie Maye Garrucha"
		})
	elif data == "67671431":
			return jsonify({
				"success": True, 
				"email": "catucod.renatojr@gmail.com",
				"teacher": "Engr. Renato Catucod Jr"
			})

@app.route("/api/email/send", methods=["GET"])
def send_to_email():
	return jsonify({
		"sid": "service_0m6u75s",
		"tid": "template_yblv37e",
		"uid": "N-AY3eWQlOhtidR9h"
	})

if __name__ == "__main__":
	app.run()

