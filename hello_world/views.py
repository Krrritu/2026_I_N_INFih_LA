from flask import Response, request

from hello_world import app
from hello_world.formater import JSON, XML, PLAIN, SUPPORTED, get_formatted

moje_imie = "Paweł"
msg = "Hello World!"


@app.route('/')
def index():
    output = (request.args.get('output') or PLAIN).lower()
    name = request.args.get('name', moje_imie)
    body = get_formatted(msg, name, output)
    if output == JSON:
        mime = 'application/json'
    elif output == XML:
        mime = 'application/xml'
    else:
        mime = 'text/plain'
    return Response(body, mimetype=mime)


@app.route('/outputs')
def supported_output():
    return ", ".join(SUPPORTED)
