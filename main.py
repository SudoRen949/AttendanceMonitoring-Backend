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
	accounts = [
		os.environ["ACCOUNT_SUASOLA"],
		os.environ["ACCOUNT_GARRUCHA"],
		os.environ["ACCOUNT_CATUCOD"]
	]
	if data is None:
		abort(400, "Expected a request body")
	# I've changed the account checking for security reasons
	for account in accounts:
		account_token = account.split("|")
		if data == account_token[0]:
			return jsonify({
				"success": True,
				"email": account_token[1],
				"teacher": account_token[2]
			})
	return jsonify({ "success": False })

@app.route("/api/email/send", methods=["GET"])
def send_to_email():
	return jsonify({
		"sid": os.environ["EMAIL_SERVICE_ID"],
		"tid": os.environ["EMAIL_TEMPLATE_ID"],
		"uid": os.environ["EMAIL_USER_ID"]
	})

if __name__ == "__main__":
	app.run()

