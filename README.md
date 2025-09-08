# ev-battery-dt
EV Battery Digital Twin (MVP)

## Quickstart (MVP)

# start services
cd docker
docker compose up -d

# start compose
cd model_api
`uvicorn app:app --host 0.0.0.0 --port 8000`

# start publisher
cd publisher
source ../venv/bin/activate
python publish_sim.py

# run consumer
python mqtt_to_ml.py
