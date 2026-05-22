"""
Minimal web entrypoint for Render.

This app is intentionally lightweight: it proves the deployment is alive and
keeps the heavy ECMWF forecast pipeline available as a script.
"""

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return """
    <h1>MC VALNERA Forecast PORTUS</h1>
    <p>Servicio desplegado correctamente.</p>
    <p>Pipeline disponible en <code>scripts/01_run_pipeline.py</code>.</p>
    <ul>
      <li>ECMWF forecast: presión + viento</li>
      <li>Modelo marea meteorológica: IB + viento + persistencia</li>
      <li>Combinación con marea astronómica</li>
      <li>Nivel total del mar previsto</li>
    </ul>
    """


@app.get("/health")
def health():
    return jsonify(status="ok", service="forecast-portus-mcvalnera")
