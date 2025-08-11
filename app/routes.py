from app import app
from flask import jsonify, request
from .calls.weathercall import get_weather
from urllib import error

@app.route('/forecast', methods=['GET'])
def get_forecast():
    latitude = request.args.get('lat')
    longitude = request.args.get('long')
    date = request.args.get('date')
    results = {}
    try:
        results = get_weather(latitude, longitude, date)
    except error.HTTPError as err:
        return err.code
    return jsonify(results)
